# Adaptive study API, BACO 2.1

All existing security, UUID receipt and no-store rules apply. New routes use `/api/v1/study`.

- `GET /overview`: `{ok,available,active_session,modules:[{id,title,competency_id,status,evidence,available,reason}],counts:{new,in_progress,independent,consolidate},policy}`. Status is `new|in_progress|independent|consolidate`; this is a transparent study heuristic, never an objective assessment of every prerequisite.
- `POST /sessions`: `{mode:'daily'|'diagnostic'|'cumulative'|'practice',mutation_id,module_id?}`. Starts or resumes an active session of that mode; practice requires a module. Returns the session object below. Daily has at most12 entries, original due queues first, with one new module at most each local day; bounded new-card admission remains the existing scheduler's quota. Diagnostic is optional; cumulative selects introduced competencies and never introduces unrelated unknown modules.
- `GET /sessions/<id>`: returns current persisted session.
- `POST /sessions/<id>/reveal`: `{expected_version,mutation_id}`. Saves reveal state and returns the session with solution. No review attempt.
- `POST /sessions/<id>/hint`: `{expected_version,mutation_id}`. Reveals next authored hint and persistently marks this step assisted. No review attempt.
- `POST /sessions/<id>/check`: `{expected_version,mutation_id,answer}`. Checks one objective number or choice response, locks first response, reveals solution; no review attempt until answer/continue. Numbers accept exact fractions such as `1/3`; multi-number tasks use an array. Choice uses option ID. Correctness is never sent with the front.
- `POST /sessions/<id>/answer`: `{expected_version,mutation_id,rating,note?,feedback_code?}`. Records answer and advances atomically. Legacy card ratings1–4, legacy exercise/practice ratings `red|orange|green`; worked examples use `viewed`. Requires revealed solution. Objective correctness and assistance override optimistic ratings; guided work never grants independent credit. Response is the next session object, plus `last_result`.
- `POST /sessions/<id>/resync`: `{expected_version,mutation_id}`. Resolves `stale_item` after another page evaluated the same item. Refreshes the captured item version, preserves solution/hint exposure and treats previously revealed work as assisted. A changed content revision invalidates an old objective check. No attempt is recorded.
- `POST /sessions/<id>/close`: `{expected_version,mutation_id}`. Ends a session without inventing attempts.
- `POST /feedback`: `{item_id,kind:'unclear'|'incorrect'|'layout'|'other',note?,mutation_id}`. Records private content feedback only.
- `GET /analytics`: aggregate private practice/review counts, competency evidence, repeated difficulty signals and explicit feedback. Self-rated and machine-checked evidence are separate.
- `GET /hints/<original-TD-id>?level=1|2|3`: read-only compiled hint for traditional review. Session hints must use the POST route to persist assistance.

An ungraded reveal, objective check or hint in another study session marks the same item and content revision assisted for the same configured local calendar date. This survives closing the first session and restarting the server. A committed attempt settles earlier exposure, preserving legitimate FSRS learning and relearning a few minutes later. The next local day is not penalized by a fixed 24-hour window. An attempt's own required reveal remains valid for ordinary proof self-assessment. This is a conservative application rule, not a measurement of how much the learner remembers.

## Session response

```
{ok:true,session_id,mode,status:'active'|'completed'|'closed',version,index,total,
 progress:{completed,total},current:null|{
  id,source:'legacy'|'practice'|'foundation',type:'card'|'exercise'|'practice',kind,
  category,competency_ids,module_id,html,front_html,back_html?,
  revealed,hint_count,hint_html:[...],hint_available,
  answer_format:null|{kind:'number',count}|{kind:'choice',options:[{id,html}]},
  checked:null|{correct,assisted},source_links?,rubric?,
  item_version,content_revision
 },last_result?}
```

`html` is front HTML. Solution exists only as `back_html` after reveal or check. `hint_html` includes only hints already requested. `kind` is `worked|guided|independent|transfer` for practice and `recall|understanding|exercise` for legacy. The current item's generic metadata must not reveal the expected answer. The same response shape is returned after every operation, allowing a reload to resume without browser storage. `current:null` means the session is complete. `source_links` and rubric appear only after reveal. Old independent review pages and endpoints remain available.

Compiled additive content lives in `assets/learning/practice-fragments.json`, map ID to `{front_html,back_html,hint_html:[...],options:[{id,html}],source_links:[...]}`. Original TD authored hints live in `assets/learning/hints-fragments.json`, map original ID to an array of3 HTML strings. These JSON files are server-only, never static-served.

## Evidence and progression

The schema2 upgrade is additive and atomic, with a coherent pre-migration SQLite backup. The original catalog, card/exercise schedules, manual marks, review history and receipts are preserved. Old schema1 backups can be restored to a new file and upgraded on launch. Practice activities use separate catalog/state/history tables. Exports include all17 tables; the personal data directory remains outside the replaceable project.

Module readiness follows the existing direct `requires` graph, traversed to the actual prerequisite knowledge. Only direct successful recall evidence supports readiness. A module with unknown prerequisites routes the default session through eligible prerequisite recalls. External foundations appear as a short reference notice from the existing catalog with usage links; `source:'foundation', kind:'worked'` uses the `viewed` action. This records a reference visit, not an assessment or mastery claim. Explicit module practice remains available without a hard gate.

Two distinct successful independent tasks establish `evidence.baseline_ready`. They may occur on the same day; this lets learning advance. `evidence.durable` additionally requires qualifying successes on at least two dates and a transfer success. Due practice or later failure signals consolidation. This is an auditable study heuristic, not a calibrated knowledge probability. Neither example viewing, guided practice, hint use nor successful advanced work grants prerequisite mastery.

The original FSRS and exercise policies are unchanged. Additive practice uses the same conservative base intervals by complexity:3/2/2/2/1 days; independent spaced successes double the cap up to90days, failures/assistance return to1day. Early success cannot increase a count or postpone an earlier due time. An explicit content revision preserves history and existing dates, invalidates current evidence and resets interval growth on the next actual attempt.

Objective answer checking verifies only the scope declared by the author. `assessment_mode:'objective-and-self'` produces `assessment:'mixed'`: the number/choice is checked mechanically, and the learner separately rates the requested explanation against the rubric. `checked.verification_scope` is `final-answer-only` or `selected-answer-only`. The response requires this second rating; merely checking a value creates no practice attempt. Wrong numeric/choice responses override an optimistic rating withred. Hints or guided work overridegreen withorange. A manual solution reveal that bypasses an available objective check cannot grant independent success. Mixed evidence contributes to both machine-checked and self-reported counts; those counts are deliberately non-exclusive, and `mixed_assessment` is explicit.

Failed independent practice or a failed original exercise creates a persisted remediation target linked to the competency. A reviewed worked example is offered, with no claim that its exact prerequisite caused the error. Cumulative checks finish without interruption; their remediation targets appear in a subsequent daily session. A target is resolved only when the learner completes its example, not when a page is loaded. Personal feedback can additionally identify unclear, incorrect or poorly laid-out content. Repeated difficulty is descriptive and never automatically diagnoses a content defect.

Read-only API calls never write attempt or mastery records. Session creation, reveal and hint actions are explicit persisted UI events, allowing resume without browser storage. Completing an original review and moving the session cursor share one transaction with both idempotency receipts. Unknown/stale versions, non-finite JSON values, unsafe fragments and unresolved references fail before learning writes.
