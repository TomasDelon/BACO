# Focused independent adaptive-code review

Reviewed on 27 November 2026. Scope: `src/adaptive.js` and `server/adaptive.py`, limited to concrete release risks in resume/retry, answer exposure, assistance, recovery after failure, queue starvation and unintended progress writes. No implementation files were changed by this reviewer.

## Confirmed blocker: cross-session answer exposure

**Initial result: reproduced. Post-fix result: resolved and independently verified.**

An answer revealed in an unfinished practice session could be reused in a diagnostic session for the same activity and receive independent-success credit. The revealing session had not yet been rated, so the item version did not change. Assistance was tracked only in that session's current step.

The reproduction used the existing isolated `AdaptiveTests` fixture and temporary SQLite storage, with no access to the user's personal learning database:

```python
first = case.reach(case.start(), 'a')
first = case.act(first, 'reveal')
second = case.start('diagnostic')
second = case.finish_current(second, answer='1/3')
```

Both sessions presented `practice:test0:a`. Before the fix, the final result was:

```json
{
  "rating": "green",
  "assisted": false,
  "qualified": true,
  "assessment": "machine_checked"
}
```

The relevant paths are `Study.act()` for `reveal` and `hint`, `_capture_entry()` for the item snapshot, and `_practice_answer()` for assistance and qualification. The frontend can reach the reproduction through the ordinary practice and diagnostic links; no forged answer, modified request or hidden endpoint is needed.

The backend owner added persisted item/revision-specific exposure records, separated by originating session, for ungraded exposure on the same configured local calendar date. Another session's same-day answer or hint exposure makes the receiving attempt assisted. A completed actual attempt settles that exposure record, preserving legitimately due minute-scale relearning. A normal attempt's own required reveal and subsequent self-assessment remain valid.

## Other reviewed transitions

No additional concrete release blocker was identified in:

- Retrying the same mutation after a missing response, including retained operation bodies and server receipts.
- Resuming a saved session after restart.
- Stale item and session versions, and resynchronization after an answer has been exposed.
- Rebuilding independent evidence after a failed independent or transfer attempt.
- Bounded remediation insertion and the daily-session queue limit.
- Read-only overview, analytics and session retrieval paths.

These findings are a focused code review. The full regression and browser suites are separate release evidence.

## Independent fix verification

The reviewer reran the exact original reproduction after the fix and checked two clean controls in separate temporary databases. All three passed:

| Scenario | Actual result |
|---|---|
| Reveal in practice, then check the same item in diagnostic without rating the first session | `assisted=true`, `qualified=false`, `rating=orange` |
| Correct numeric check in an otherwise clean single session | `assisted=false`, `qualified=true`, `rating=green` |
| Self-assessed proof after its own ordinary answer reveal | `assisted=false`, `qualified=true`, `rating=green`, `assessment=self_report` |

The reviewer reran all three cases on the final local-calendar-date implementation, then reread the persisted exposure key, date comparison, revision filtering, per-session separation and transaction placement. Using the configured date avoids penalizing an evening exposure when an exercise is legitimately due the next morning. Settling the exposure after a real graded attempt preserves minute-scale FSRS learning and relearning. These are conservative application rules, not scientifically calibrated forgetting constants. No further scope expansion or implementation edits were performed by this reviewer.

Reviewed implementation hashes:

| File | SHA-256 |
|---|---|

| `src/adaptive.js` | `f1eba220fee7a8afcdef675ef4d63a89df340c28f4a8d393c3daeeccb7170f7c` |
| `server/adaptive.py` | `2dae87c56908450c195a64ff773624cd56fcf532197e67f3e7b426a8b99f0461` |
