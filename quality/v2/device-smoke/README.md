# Native Chrome smoke evidence

The successful candidate run is `run-OWGbGw/result.json`. It exercised the complete BACO 2.0.0 application through its real HTTP service with an isolated temporary database on port 18769. All seven check groups passed, six PNG screenshots were captured at widths 1100 and 390, and the owned browser and temporary profile were removed successfully.

The harness uses Node's built-in WebSocket and the Chrome DevTools Protocol. It does not install or import a browser driver. The candidate run used the workspace Node runtime and `/tmp/chromium`; it is distinct from the subsequent native-device verification.

## Native-device command

From the validated project directory, with Node 22 or later and Chrome available:

```sh
.venv/bin/python tests/run_browser.py --script tests/device_smoke.cjs --port 18769
```

The runner creates and disposes its own test database. It supplies `BACO_TEST_ORIGIN`. The harness rejects port 8765, non-loopback origins, an implicit port, and any pre-existing learning activity before performing a mutation. It never resets a database. Chrome defaults to `/usr/bin/google-chrome` and retains its native sandbox.

Optional `BACO_DEVICE_CHROME` selects the browser binary. Optional `BACO_DEVICE_SMOKE_OUTPUT_DIR` selects the evidence parent directory; every run creates a unique child directory. Only a container that requires it should explicitly set `BACO_DEVICE_NO_SANDBOX=1`.

## Observed checks

- App and content versions are 2.0.0, and the test state is pristine.
- The nested TD4 exercise 12(4)(c) mark changes to green through the UI, persists after a real reload, and creates no attempt.
- Exercise practice initially hides its correction, grades, and source links. Revealing and grading it orange records exactly one review and synchronizes the TD mark.
- A new flashcard initially hides its answer, grades, and source links. Revealing and grading it Bien records exactly one review and advances to a closed new card.
- No learning state is stored in localStorage, sessionStorage, IndexedDB, or cookies.
- Desktop and mobile document widths stay within the viewport. There are no runtime exceptions, console errors, failed app requests, or external requests.
- Exactly three state-changing HTTP requests occur: one manual mark, one exercise review, and one card review.

The exercise and card mobile screenshots were also inspected visually. Wide canonical mathematics can use the existing MathReact equation scroller; there is no page-level horizontal overflow.

## Preserved harness development failures

`run-E59ehi` records an initial harness race during document replacement after reload. The harness was corrected to wait for a complete document and tolerate a temporarily absent document root.

`run-olcRWZ` records an initial CDP polling predicate that returned a DOM object, which could not be serialized with `returnByValue`. Polling now explicitly converts predicates to Boolean.

Both failures occurred in disposable test databases, and both cleaned their owned browser and profile. Their diagnostics are preserved. The corrected harness passed in `run-OWGbGw`.
