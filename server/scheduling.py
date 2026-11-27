"""Actual py-fsrs adapter and independent, calendar-based exercise policy.

The configurable numeric defaults are conservative engineering hypotheses,
not predictions of individual learning outcomes. Manual marks are not reviews.
"""
from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
from functools import lru_cache
from hashlib import sha256
from importlib.metadata import version
from zoneinfo import ZoneInfo

from fsrs import Card, Rating, ReviewLog, Scheduler

UTC = timezone.utc
DEFAULT_POLICY = {
    "version": "complexity-1",
    "exercise_version": "exercise-v2-complexity-1",
    "card_version": "fsrs-6.3.3-complexity-1",
    "base_days": {"1": 3, "2": 2, "3": 2, "4": 2, "5": 1},
    "retention": {"1": .90, "2": .93, "3": .95, "4": .95, "5": .95},
    "card_max_days": 365,
    "exercise_max_days": 90,
    "timezone": "Europe/Paris",
    "new_limit": 15,
}


def utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        raise ValueError("A timezone-aware clock is required")
    return value.astimezone(UTC)


def iso(value: datetime) -> str:
    return utc(value).isoformat()


def local_day(value: datetime, tz: str = "Europe/Paris") -> date:
    return utc(value).astimezone(ZoneInfo(tz)).date()


def validate_policy(policy: dict) -> dict:
    if not isinstance(policy, dict) or set(policy) != set(DEFAULT_POLICY):
        raise ValueError("Invalid scheduling policy fields")
    for key in ("version", "exercise_version", "card_version"):
        if not isinstance(policy[key], str) or not policy[key].strip():
            raise ValueError("Policy versions must be nonempty strings")
    for key in ("base_days", "retention"):
        if set(policy[key]) != {"1", "2", "3", "4", "5"}:
            raise ValueError("A policy must cover exactly five complexity levels")
    if any(type(x) is not int or not 1 <= x <= 365 for x in policy["base_days"].values()):
        raise ValueError("Invalid base interval")
    if any(type(x) not in (float, int) or not .5 <= x < 1 for x in policy["retention"].values()):
        raise ValueError("Invalid retention target")
    for key, ceiling in (("card_max_days", 365), ("exercise_max_days", 90)):
        if type(policy[key]) is not int or not 1 <= policy[key] <= ceiling:
            raise ValueError("Invalid absolute interval ceiling")
    if type(policy["new_limit"]) is not int or not 0 <= policy["new_limit"] <= 1000:
        raise ValueError("Invalid daily new limit")
    ZoneInfo(policy["timezone"])
    return policy


def qualification(correct: bool, count: int, last_success: str | None,
                  old_due: str | None, now: datetime, *, is_exercise: bool,
                  tz: str) -> dict:
    """Use pre-attempt due and last qualifying date, never the newly computed due."""
    now = utc(now)
    if not correct:
        return {"count": 0, "last_success": None, "qualified": False,
                "reason": "failed_or_assisted"}
    if not count or not last_success:
        return {"count": 1, "last_success": iso(now), "qualified": True,
                "reason": "first_independent_success"}
    later_day = local_day(now, tz) > local_day(datetime.fromisoformat(last_success), tz)
    due_reached = bool(old_due) and (
        local_day(now, tz) >= date.fromisoformat(old_due) if is_exercise
        else now >= datetime.fromisoformat(old_due))
    if later_day and due_reached:
        return {"count": count + 1, "last_success": iso(now), "qualified": True,
                "reason": "due_and_later_local_date"}
    return {"count": count, "last_success": last_success, "qualified": False,
            "reason": "same_local_date" if not later_day else "before_previous_due"}


def expanded_cap(base: int, count: int, maximum: int) -> int:
    # A huge persisted counter can never trigger huge integer exponentiation.
    return min(maximum, base * 2 ** min(16, max(0, count - 1)))


@lru_cache(maxsize=256)
def _scheduler(retention: float, cap: int, fuzzing: bool) -> Scheduler:
    return Scheduler(desired_retention=retention, maximum_interval=cap,
                     learning_steps=(timedelta(minutes=1), timedelta(minutes=10)),
                     relearning_steps=(timedelta(minutes=10),), enable_fuzzing=fuzzing)


def review_card(item_id: str, complexity: int, state: dict | None, rating: int,
                now: datetime, policy: dict = DEFAULT_POLICY, *, fuzzing: bool = True,
                fresh_revision: bool = False) -> dict:
    if type(complexity) is not int or complexity not in range(1, 6):
        raise ValueError("Invalid complexity")
    if type(rating) is not int or rating not in (1, 2, 3, 4):
        raise ValueError("Invalid card rating")
    if version("fsrs") != "6.3.3":
        raise RuntimeError("BACO requires the validated fsrs==6.3.3 wheel")
    now = utc(now)
    old = state or {}
    count = 0 if fresh_revision else old.get("qualifying_count", 0)
    last = None if fresh_revision else old.get("last_success")
    q = qualification(rating != 1, count, last, old.get("due"), now,
                      is_exercise=False, tz=policy["timezone"])
    cap = expanded_cap(policy["base_days"][str(complexity)], q["count"], policy["card_max_days"])
    retention = policy["retention"][str(complexity)]
    scheduler = _scheduler(retention, cap, fuzzing)
    # The opaque numeric FSRS identity is deterministic, while the canonical
    # application identity is the registered string and never a content hash.
    card = Card.from_dict(old["fsrs_card"]) if old.get("fsrs_card") else Card(
        card_id=int.from_bytes(sha256(item_id.encode()).digest()[:8], "big") >> 1,
        due=now)
    if card.last_review and now < card.last_review:
        raise ValueError("Clock moved before the last review")
    actual_card, actual_log = scheduler.review_card(card, Rating(rating), review_datetime=now)
    # Fail closed if upstream behavior ever violates the tested ceiling.
    if not now < actual_card.due <= now + timedelta(days=cap):
        raise RuntimeError("FSRS returned an interval outside the validated cap")
    serialized = actual_card.to_dict()
    if Card.from_dict(serialized).to_dict() != serialized:
        raise RuntimeError("FSRS state round trip failed")
    log = actual_log.to_dict()
    if ReviewLog.from_dict(log).to_dict() != log:
        raise RuntimeError("FSRS review log round trip failed")
    return {"due": serialized["due"], "fsrs_card": serialized,
            "fsrs_log": log, "qualifying_count": q["count"],
            "last_success": q["last_success"], "qualified": q["qualified"],
            "qualification_reason": q["reason"], "old_count": old.get("qualifying_count", 0),
            "config": {"policy_version": policy["card_version"],
                       "fsrs_version": "6.3.3", "complexity": complexity,
                       "scheduler": scheduler.to_dict(), "cap_days": cap}}


def exercise_schedule(complexity: int, state: dict | None, status: str,
                      now: datetime, policy: dict = DEFAULT_POLICY, *, manual=False,
                      fresh_revision=False) -> dict:
    if type(complexity) is not int or complexity not in range(1, 6):
        raise ValueError("Invalid complexity")
    if status not in (("none", "green", "orange", "red") if manual else ("green", "orange", "red")):
        raise ValueError("Invalid exercise rating")
    now = utc(now)
    old = state or {}
    if manual:
        q = {"count": 0, "last_success": None, "qualified": False,
             "reason": "manual_mark_not_an_attempt"}
    else:
        q = qualification(status == "green", 0 if fresh_revision else old.get("qualifying_count", 0),
                          None if fresh_revision else old.get("last_success"), old.get("due"),
                          now, is_exercise=True, tz=policy["timezone"])
    base = policy["base_days"][str(complexity)]
    interval = (1 if status == "red" else min(policy["exercise_max_days"], max(1, (base + 1) // 2)) if status == "orange"
                else expanded_cap(base, q["count"], policy["exercise_max_days"]) if status != "none" else None)
    due = (local_day(now, policy["timezone"]) + timedelta(days=interval)).isoformat() if interval else None
    if not manual and status == "green" and not q["qualified"] and old.get("due"):
        due = min(due, old["due"])
    return {"status": status, "due": due, "qualifying_count": q["count"],
            "last_success": q["last_success"], "qualified": q["qualified"],
            "qualification_reason": q["reason"], "old_count": old.get("qualifying_count", 0),
            "config": {"policy_version": policy["exercise_version"], "complexity": complexity,
                       "base_days": base, "interval_days": interval, "timezone": policy["timezone"],
                       "maximum_interval": policy["exercise_max_days"]}}
