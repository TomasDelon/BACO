"""Ordering tests: interleaving never jumps ahead of older priority buckets."""
import unittest

from server.queues import admit_new, interleave_ties


def pair(identifier, due, knowledge, *, td="td1", category="recall", order=0):
    return ({"id":identifier,"knowledge_ids":[knowledge],"td":td,"category":category,"order":order},
            {"due":due,"status":"red"})


class QueueOrderingTests(unittest.TestCase):
    def test_same_due_siblings_alternate_but_older_due_stays_first(self):
        entries = [pair("a","2026-01-01T00:00:00+00:00","k1"),
                   pair("b","2026-01-02T00:00:00+00:00","k1"),
                   pair("c","2026-01-02T00:00:00+00:00","k1"),
                   pair("d","2026-01-02T00:00:00+00:00","k2")]
        previous = {"knowledge_ids":["k1"]}
        result = interleave_ties(entries, lambda x:x[1]["due"], "card", previous)
        self.assertEqual([x[0]["id"] for x in result], ["a","d","b","c"])

    def test_exact_timestamp_boundary_is_not_crossed(self):
        entries = [pair("a","2026-01-01T12:00:00+00:00","k1"),
                   pair("b","2026-01-01T12:00:01+00:00","k2")]
        result = interleave_ties(entries, lambda x:x[1]["due"], "card", {"knowledge_ids":["k1"]})
        self.assertEqual([x[0]["id"] for x in result], ["a","b"])

    def test_exercise_same_priority_alternates_tds_with_stable_ids(self):
        entries = [pair("a","2026-01-01","k",td="td1"), pair("b","2026-01-01","k",td="td1"),
                   pair("c","2026-01-01","k",td="td2")]
        result = interleave_ties(entries, lambda x:(x[1]["due"],0,-4), "exercise", {"td":"td1"})
        self.assertEqual([x[0]["id"] for x in result], ["c","a","b"])

    def test_supported_understanding_interleaves_after_unrelated_gap(self):
        entries = [pair("recall-a",None,"a",order=1), pair("recall-b",None,"b",order=2),
                   pair("recall-c",None,"c",order=3), pair("understanding-a",None,"a",category="understanding",order=100)]
        result = admit_new(entries, 4, set(), None)
        self.assertEqual([x[0]["id"] for x in result], ["recall-a","recall-b","understanding-a","recall-c"])

    def test_unknown_prerequisite_is_not_an_artificial_lock(self):
        entries = [pair("understanding-a",None,"a",category="understanding",order=1)]
        self.assertEqual(len(admit_new(entries, 1, set(), None)), 1)


if __name__ == "__main__":
    unittest.main()
