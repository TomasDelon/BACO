# TD4 and TD5: independent browser and visual review

## Result

**Final result: PASS.** The desktop and mobile layouts are coherent and free of page-wide overflow. Mathematical corrections, bold question labels, matrices and aligned calculations render cleanly. Both mobile readability findings were repaired by the coordinator and then verified in a focused followup. The reviewer did not edit a site or source file.

## Environment and coverage

The actual `/tmp/chromium` executable was launched through the recovered MathReact Playwright package. Each page was inspected at 1100 × 1000 and 390 × 1000 CSS pixels. The review waited for `html.dataset.tdReady` and loaded fonts, captured the collapsed page, then opened every correction using the actual “Tout afficher” control. Screenshots cover TD4 minimum-existence labels, Hessian calculations, quadratic proofs, projection geometry, composite optimization, and TD5 Kantorovich, exact line search, zigzag geometry and constant-step spectral convergence.

| Page | Width | Document width | Open corrections | Display equations | Bold labels checked | Page errors |
|---|---:|---:|---:|---:|---:|---:|
| TD4 | 1100 | 1100 | 13 | 67 | 78 | 0 |
| TD4 | 390 | 390 | 13 | 67 | 78 | 0 |
| TD5 | 1100 | 1100 | 4 | 41 | 37 | 0 |
| TD5 | 390 | 390 | 4 | 41 | 37 | 0 |

All checked numeric and letter labels have computed font weight 700. Both SVG images load. No unbounded visible element exceeds the viewport in these snapshots. The two mobile issues concern text size, not clipping or incorrect mathematics.

## Initial findings, now resolved

### V45-01: mobile figure labels

The projection and zigzag figures scale to 328 px inside their correction panels. Their geometry remains correct, but embedded text becomes roughly 7–8 px. The zigzag parameter line and iterate labels are particularly small. The desktop figures are clear.

- Evidence: `visual-td4-td5/td4-mobile-projection.png` and `visual-td4-td5/td5-mobile-zigzag.png`.
- Proposed repair: a bounded horizontal figure viewport with a readable minimum graphic width, or an enlargement interaction. Neither requires global page overflow.

### V45-02: TD4 correction 9 equation

The two-sum stationarity equation has intrinsic SVG width 386.25 pt, about 515 CSS pixels, but is rendered at 328 px on the mobile page. Its 0.637 scale makes the mathematical text roughly 8.5 px. This is the least readable display formula found.

- Evidence: `visual-td4-td5/td4-mobile-longest-equation.png`.
- Location: display equation index 43, within `#correction-9`.
- Proposed repair: preserve intrinsic SVG width inside the intended bounded horizontal formula scroller, or shorten this specific formula layout.
- TD5’s most compressed display formula remains at approximately 0.787 scale and is legible in the inspected screenshot.

## Positive visual checks

- Closed and opened correction states retain the approved visual hierarchy.
- Bold numbers and letters remain clear in statements and corrections.
- Projection labels and angle relation are positioned correctly at desktop width.
- The zigzag sequence, ellipses and iterate labels render without a missing asset or broken symbol.
- Hessian matrices, brackets, summations, aligned inequality proofs and the endpoint cases in the convergence proofs render correctly in the inspected views.
- No cropped hypothesis, overlapping heading or broken mathematical glyph was found.

## Evidence and limits

The `visual-td4-td5` folder contains 34 screenshots and formula-scale measurements, including six fresh before/after-scroll images for the repairs. Raw DOM observations are in `visual-td4-td5-metrics.json`; the concise machine-readable report is `visual-td4-td5.json`. Shared navigation and exhaustive control tests are handled independently by the coordinator. A later visual repair should be checked against fresh screenshots and updated HTML hashes.

| HTML | SHA-256 at review |
|---|---|
| td4.html | `eebebe316a79cbc0a24c4d3ebebfef315dbc70e4585812ce8aba148859053d73` |
| td5.html | `e3662d9b00460ef739c5dc4b22d42ae4c0543d8674fbd8346cf6be08624e5fd2` |

## Focused followup: PASS

Only the three affected mobile views were rechecked after regeneration. The actual browser again used a 390 × 1000 viewport. Each scroller was focused through its real `tabindex=0` interface, then native `ArrowRight` key events were sent until its right edge was reached. The six resulting screenshots were visually inspected.

| Affected content | Viewport width | Rendered content width | Keyboard right-edge position | Page width before/after |
|---|---:|---:|---:|---:|
| TD4 correction 9 formula | 328 px | 515 px SVG | 188 px of 188 px | 390 / 390 px |
| TD4 projection figure | 328 px | 560 px image | 232 px of 232 px | 390 / 390 px |
| TD5 zigzag figure | 328 px | 560 px image | 232 px of 232 px | 390 / 390 px |

The formula now keeps its intrinsic scale; both figures have readable labels. Content at the right edge is accessible by keyboard, focus remains visible, and no page-wide overflow or browser error occurs. The positioning repair also contains the accessible MathML inside its formula scroller.

Detailed followup measurements: `visual-td4-td5-focused.json`.

| Final HTML | SHA-256 after repair |
|---|---|
| td4.html | `3c20f3d3b61f39deb1397320068f8048898840dfafc37203e3fda7912c970fe7` |
| td5.html | `9506488ff479baf2958173f6d90965a929a741c0038423765c4038569fb1c6c3` |
