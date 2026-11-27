"""Fixed-clock tests of actual FSRS and the independent exercise policy."""
from datetime import datetime, timedelta, timezone
import json
import unittest
from unittest.mock import patch

from fsrs import Card, ReviewLog, Scheduler, State
from server.scheduling import (DEFAULT_POLICY, expanded_cap, exercise_schedule,
                               local_day, qualification, review_card, validate_policy)

NOW = datetime(2026, 11, 27, 12, tzinfo=timezone.utc)


class SchedulingTests(unittest.TestCase):
    def test_first_easy_each_complexity_and_production_fuzzing(self):
        for level, cap in enumerate((3, 2, 2, 2, 1), 1):
            for fuzzing in (False, True):
                for random_value in (0.0, .4999, .9999999999):
                    with self.subTest(level=level, fuzzing=fuzzing, random=random_value), patch("fsrs.scheduler.random", return_value=random_value):
                        result = review_card("recall:first", level, None, 4, NOW, fuzzing=fuzzing)
                        self.assertEqual(result["config"]["cap_days"], cap)
                        self.assertLessEqual(datetime.fromisoformat(result["due"]), NOW + timedelta(days=cap))
                        self.assertEqual(result["due"], result["fsrs_card"]["due"])
                        self.assertEqual(result["config"]["scheduler"]["desired_retention"], DEFAULT_POLICY["retention"][str(level)])

    def test_actual_fsrs_result_state_and_log_unchanged(self):
        result = review_card("recall:identity", 5, None, 4, NOW, fuzzing=False)
        initial = Card(card_id=result["fsrs_card"]["card_id"], due=NOW)
        scheduler = Scheduler.from_dict(result["config"]["scheduler"])
        expected_card, expected_log = scheduler.review_card(initial, 4, review_datetime=NOW)
        self.assertEqual(result["fsrs_card"], expected_card.to_dict())
        self.assertEqual(result["fsrs_log"], expected_log.to_dict())
        self.assertEqual(Card.from_json(json.dumps(result["fsrs_card"])).to_dict(), result["fsrs_card"])
        self.assertEqual(ReviewLog.from_json(json.dumps(result["fsrs_log"])).to_dict(), result["fsrs_log"])

    def test_minute_learning_graduation_relearning_preserved(self):
        first = review_card("card:learning", 5, None, 1, NOW, fuzzing=False)
        self.assertEqual(datetime.fromisoformat(first["due"]) - NOW, timedelta(minutes=1))
        t = datetime.fromisoformat(first["due"])
        good = review_card("card:learning", 5, first, 3, t, fuzzing=False)
        self.assertEqual(datetime.fromisoformat(good["due"]) - t, timedelta(minutes=10))
        t = datetime.fromisoformat(good["due"])
        graduated = review_card("card:learning", 5, good, 3, t, fuzzing=False)
        self.assertEqual(graduated["fsrs_card"]["state"], State.Review.value)
        self.assertEqual(graduated["qualifying_count"], 1)
        self.assertEqual(graduated["config"]["cap_days"], 1)
        t = datetime.fromisoformat(graduated["due"])
        failure = review_card("card:learning", 5, graduated, 1, t, fuzzing=False)
        self.assertEqual(failure["qualifying_count"], 0)
        self.assertIsNone(failure["last_success"])
        self.assertEqual(datetime.fromisoformat(failure["due"]) - t, timedelta(minutes=10))
        t = datetime.fromisoformat(failure["due"])
        relearned = review_card("card:learning", 5, failure, 3, t, fuzzing=False)
        self.assertLessEqual(datetime.fromisoformat(relearned["due"]) - t, timedelta(days=1))

    def test_repeated_early_and_same_day_reviews_never_expand_tier(self):
        state = review_card("card:same-day", 4, None, 4, NOW, fuzzing=False)
        for minute in range(1, 20):
            state = review_card("card:same-day", 4, state, 4, NOW + timedelta(minutes=minute), fuzzing=False)
            self.assertEqual(state["qualifying_count"], 1)
            self.assertEqual(state["config"]["cap_days"], 2)
        later_but_early = NOW + timedelta(days=1)
        state = review_card("card:same-day", 4, state, 3, later_but_early, fuzzing=False)
        self.assertEqual(state["qualifying_count"], 1)
        self.assertEqual(state["qualification_reason"], "before_previous_due")
        on_due = datetime.fromisoformat(state["due"])
        state = review_card("card:same-day", 4, state, 3, on_due, fuzzing=False)
        self.assertEqual(state["qualifying_count"], 2)
        self.assertEqual(state["config"]["cap_days"], 4)

    def test_hard_is_correct_and_again_resets_after_mastery(self):
        state = review_card("card:hard", 2, None, 2, NOW, fuzzing=False)
        self.assertEqual(state["qualifying_count"], 1)
        for _ in range(8):
            t = max(datetime.fromisoformat(state["due"]), datetime.fromisoformat(state["last_success"]) + timedelta(days=1))
            state = review_card("card:hard", 2, state, 4, t, fuzzing=False)
        self.assertGreater(state["qualifying_count"], 5)
        failed = review_card("card:hard", 2, state, 1, datetime.fromisoformat(state["due"]), fuzzing=False)
        self.assertEqual(failed["config"]["cap_days"], 2)
        self.assertEqual(failed["qualifying_count"], 0)

    def test_production_fuzzing_later_caps_are_hard_bounds(self):
        for level in range(1, 6):
            state = None
            current = NOW
            for index in range(12):
                with patch("fsrs.scheduler.random", return_value=.999999999999):
                    state = review_card(f"card:fuzz:{level}", level, state, 4, current, fuzzing=True)
                self.assertLessEqual(datetime.fromisoformat(state["due"]) - current,
                                     timedelta(days=state["config"]["cap_days"]))
                self.assertLessEqual(state["config"]["cap_days"], 365)
                current = datetime.fromisoformat(state["due"])

    def test_huge_counter_is_bounded_before_exponentiation(self):
        self.assertEqual(expanded_cap(3, 10**100, 365), 365)
        self.assertEqual(expanded_cap(1, 10**100, 90), 90)

    def test_all_exercise_manual_and_first_review_intervals(self):
        for level, expected in enumerate(((1, 2, 3), (1, 1, 2), (1, 1, 2), (1, 1, 2), (1, 1, 1)), 1):
            for status, interval in zip(("red", "orange", "green"), expected):
                for manual in (False, True):
                    result = exercise_schedule(level, None, status, NOW, manual=manual)
                    self.assertEqual(result["due"], (local_day(NOW) + timedelta(days=interval)).isoformat())
                    self.assertEqual(result["qualifying_count"], int(status == "green" and not manual))
                    self.assertEqual(result["qualified"], status == "green" and not manual)

    def test_exercise_spaced_green_sequences_and_ninety_day_cap(self):
        for level, intervals in ((1, [3,6,12,24,48,90,90]), (4, [2,4,8,16,32,64,90]), (5, [1,2,4,8,16,32,64,90])):
            state, current = None, NOW
            for index, interval in enumerate(intervals):
                state = exercise_schedule(level, state, "green", current)
                self.assertEqual(state["due"], (local_day(current) + timedelta(days=interval)).isoformat())
                self.assertEqual(state["qualifying_count"], index + 1)
                current = datetime.fromisoformat(state["due"]).replace(hour=12, tzinfo=timezone.utc)

    def test_custom_policy_respects_exercise_ceiling_for_every_grade(self):
        # Configurable bases can exceed the separate exercise ceiling. No grade,
        # including assisted orange, may schedule beyond that declared ceiling.
        for ceiling in (1, 90):
            policy = {**DEFAULT_POLICY, "base_days": {str(n): 365 for n in range(1, 6)},
                      "exercise_max_days": ceiling}
            validate_policy(policy)
            for status in ("red", "orange", "green"):
                for manual in (False, True):
                    result = exercise_schedule(5, None, status, NOW, policy, manual=manual)
                    interval = 1 if status == "red" else ceiling
                    self.assertEqual(result["config"]["interval_days"], interval)
                    self.assertEqual(result["due"], (local_day(NOW) + timedelta(days=interval)).isoformat())

    def test_early_exercise_success_preserves_earlier_due(self):
        first = exercise_schedule(1, None, "green", NOW)
        for t in (NOW + timedelta(minutes=10), NOW + timedelta(days=1), NOW + timedelta(days=2)):
            repeated = exercise_schedule(1, first, "green", t)
            self.assertEqual(repeated["qualifying_count"], 1)
            self.assertEqual(repeated["due"], first["due"])
        manual = exercise_schedule(1, first, "red", NOW, manual=True)
        first_after_manual = exercise_schedule(1, manual, "green", NOW + timedelta(minutes=5))
        self.assertEqual(first_after_manual["qualifying_count"], 1)
        self.assertEqual(first_after_manual["due"], first["due"])

    def test_exercise_orange_red_and_manual_reset_mastery(self):
        old = {"qualifying_count": 9, "last_success": NOW.isoformat(), "due": "2026-12-01"}
        for status in ("red", "orange"):
            changed = exercise_schedule(5, old, status, NOW)
            self.assertEqual(changed["qualifying_count"], 0)
            self.assertIsNone(changed["last_success"])
        for status in ("green", "orange", "red", "none"):
            changed = exercise_schedule(5, old, status, NOW, manual=True)
            self.assertEqual(changed["qualifying_count"], 0)
            self.assertFalse(changed["qualified"])
        self.assertIsNone(exercise_schedule(5, old, "none", NOW, manual=True)["due"])

    def test_local_midnight_and_dst_dates(self):
        before_midnight = datetime(2026, 11, 27, 22, 59, tzinfo=timezone.utc)
        after_midnight = before_midnight + timedelta(minutes=2)
        self.assertEqual(local_day(after_midnight).isoformat(), "2026-11-28")
        qualified = qualification(True, 1, before_midnight.isoformat(), "2026-11-28", after_midnight,
                                  is_exercise=True, tz="Europe/Paris")
        self.assertTrue(qualified["qualified"])
        for day in (datetime(2026,3,28,23,30,tzinfo=timezone.utc), datetime(2026,10,24,22,30,tzinfo=timezone.utc)):
            result = exercise_schedule(5, None, "green", day)
            self.assertEqual(result["due"], (local_day(day) + timedelta(days=1)).isoformat())
        same_fall_day = qualification(True, 1, "2026-10-25T00:30:00+00:00", "2026-10-25", datetime(2026,10,25,1,30,tzinfo=timezone.utc), is_exercise=True,tz="Europe/Paris")
        self.assertFalse(same_fall_day["qualified"])

    def test_invalid_metadata_and_clock_fail_before_fsrs(self):
        for bad in (0, 6, True, 1.5, "2"):
            with self.assertRaises(ValueError):
                review_card("card", bad, None, 4, NOW)
        with self.assertRaises(ValueError):
            review_card("card", 3, None, True, NOW)
        with self.assertRaises(ValueError):
            review_card("card", 3, None, 4, NOW.replace(tzinfo=None))
        with self.assertRaises(ValueError):
            validate_policy({**DEFAULT_POLICY, "new_limit": -1})


if __name__ == "__main__":
    unittest.main()
