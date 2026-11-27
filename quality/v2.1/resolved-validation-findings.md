# Resolved integration findings

This file preserves the distinction between an initial failed check and the final result.

1. **Figure identities in the new fragment compiler.** Three batches initially stopped because reused image blocks had no build identity. The compiler now assigns deterministic figure identities within each fragment. Original source images and mathematical content were unchanged. All 23 final publication receipts are complete; earlier failures remain in `publish/failed-attempts/`.
2. **Desktop disclosure test setup.** The first HTTP regression tried to click a chevron before hovering its question row. The supplied component deliberately hides that control until hover or keyboard focus. The test now performs a real row hover before clicking. No application style was changed and no forced click was used. The final nine-page HTTP acceptance passes; the initial fixture failure remains separately named in `legacy-browser/`.
3. **Ungraded exposure between study modes.** An independently reproduced bug allowed an answer viewed in one unfinished session to count as unassisted work in another. Item/revision-specific, same-local-date exposure now persists across sessions and restart. A real completed attempt settles that exposure, preserving legitimate minute relearning; the next local date remains eligible. Independent reproduction and boundary tests pass.
4. **Stale mathematical fragments.** The runtime now rejects new authored blocks whose compiled source digests do not match. It also requires the complete three-level TD hint bank and its pinned original-question hash before opening personal storage.

The pedagogical review records its separate mathematical wording and context findings in `independent-pedagogical-review.json`. All reported finding groups were repaired and checked against the frozen source hashes.
