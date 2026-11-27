# Independent visual QA: TD1 and TD2

## Scope and result

The final self-contained `site/td1.html` and `site/td2.html` were opened with the recovered Playwright runtime and the actual `/tmp/chromium` executable. Every capture waited for `html.dataset.tdReady === "true"`, loaded document fonts and completed images.

**Layout passes at 1100px desktop and 390px mobile.** No global horizontal overflow, overlapping content or clipped content was found in the inspected regions. The initial minor mobile readability observation was fixed and independently verified in the focused follow-up below.

The review saved and visually inspected 22 screenshots. It covered both page entries, first definitions, opened first corrections, TD1 matrices and quadratic-form figure, TD2 gauge correction, the convex-segment diagram and the diamond figure.

## Measurements

| Page | Viewport | Document width | Corrections opened | Bold question labels | Nonbold labels | JavaScript errors |
|---|---:|---:|---:|---:|---:|---:|
| TD1 | 1100px | 1100px | 6 | 30 | 0 | 0 |
| TD1 | 390px | 390px | 6 | 30 | 0 | 0 |
| TD2 | 1100px | 1100px | 12 | 28 | 0 | 0 |
| TD2 | 390px | 390px | 12 | 28 | 0 | 0 |

All parenthesized question labels render with computed font weight 700 in both statements and opened corrections. All image resources load. All correction bodies remain closed initially. Opening them does not increase the global document width.

## Visual assessment

The navigation, page headings, table of contents, numbered callout badges and correction headers remain aligned at both widths. On mobile, the table of contents switches to a readable single-column layout. Long headings wrap inside their containers.

TD1 matrix brackets, subscripts, transposes and aligned quadratic-form calculations render correctly. The 2-by-2 example matrix and the block-diagonal matrix are complete and have no broken delimiters. The positive/indefinite quadratic-form graph displays both curves and signs correctly. Its small tick labels are compressed on mobile, although the qualitative comparison remains visible.

TD2's convex-segment diagram is fully contained and readable. The diamond figure has correctly placed labels at all four vertices, a visible origin and the norm condition inside. It remains legible on mobile. The gauge proof displays its fractions, parameter substitutions and inequality chain without overlap.

## Initial minor finding, now resolved: long equations shrink on mobile

In `#diff` on TD1 at 390px, the equation SVG has intrinsic width 339.37pt, approximately 452.49px. Its `max-width:100%` reduces the rendered width to 328px. The surrounding mathematical text starts around 13.3px but is effectively reduced to roughly 9.6px. The longer aligned quadratic calculations in correction 1 show the same behavior.

This is not clipping or global overflow. It is a readability concern because the intended bounded formula scrolling is not used for these formulas. Root was notified with exact measurements and screenshots. No content or site modifications were made during this independent review.

Evidence: `td1-390-definition.png` and `td1-390-correction1.png` in `audit/visual-td1-td2/`.

## Evidence and limits

The JSON receipt records browser version, exact HTML hashes, initial and opened-page measurements, label counts, image states and screenshot paths. The screenshot directory is `audit/visual-td1-td2/`.

This is focused visual QA rather than an exhaustive screenshot of every vertical region. All correction bodies were opened for global width and label measurements. The publishing owner performs complete navigation and control checks separately.

## Focused resolution verification

The regenerated TD1 and TD2 files were re-opened at 390px. The differential definition, first aligned quadratic calculation and two-panel sign figure were checked at both horizontal scroll limits. Six new screenshots, named `td1-390-resolved-*.png`, were visually inspected. No full QA rerun was needed.

| Target | Bounded container | Content width | Scroll range checked |
|---|---:|---:|---:|
| Differential formula | 328px | 452.48px | 0 to 125px |
| Aligned quadratic calculation | 328px | 404.56px | 0 to 78px |
| Sign figure | 350px | 560px | 0 to 210px |

The mathematical text and figure labels now keep their readable size. The beginning and end of each target can both be reached. On both TD pages, the document and body remain 390px wide; attempting to scroll the global page horizontally leaves `window.scrollX` equal to zero.

An intermediate overflow from the absolutely positioned accessible MathML was reported during this follow-up. Root added a positioning context to the equation container. The final measurements and screenshots above verify that the regression is resolved.

The current independent visual verdict is **PASS, with no unresolved visual finding in the reviewed scope**. Final HTML hashes, measurements and evidence paths are recorded in `audit/visual-td1-td2-focused.json` and referenced by the main JSON audit.
