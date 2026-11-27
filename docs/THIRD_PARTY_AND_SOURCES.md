# Third-party components and source material

BACO preserves the existing notices for its dependencies and its source material. This release does not assign a new blanket license to the course, authored mathematical text, figures or MathReact components. The presence of material in a public repository does not replace its existing permissions.

## Application dependencies

The local server uses the exact Python packages in `requirements.lock`, including Flask 3.1.3 and FSRS 6.3.3. Their offline installation wheels are in `wheelhouse/`; notices are in `licenses/`. The wheels target Linux x86_64 with CPython 3.11 through 3.14. The setup script verifies the locked wheel hashes.

The existing browser application uses React and React DOM 19.3.1. The build uses esbuild 0.28.2. Their notices, and notices for fonts and mathematical rendering dependencies, remain in `licenses/`. The complete versions are recorded by `package.json` and the existing dependency provenance records. No dependency license is replaced by this document.

## MathReact

The delivered course, TDs and study fragments were authored through the project's canonical MathReact pipeline. Rebuilding mathematical documents requires the authorized MathReact Studio 1.3.0 kit and renderer 0.7.1, together with its actual Node, Python, XeLaTeX and browser dependencies. These requirements are separate from studying the already compiled application.

The private runtime and its archive are excluded from the public release. The release contains canonical editable content, existing application components, compiled pages and local rendering assets. It does not ship a substitute mathematical renderer. Runtime ownership, licensing and authoring permissions remain those of the original component provider.

The compact question component comes from the user-supplied MathReact Questions Repliables Kit. Its original README, provenance and the BACO integration notes are retained in `docs/components/`. The source stylesheet is reused; the integration notes identify the adaptations.

## Mathematical and pedagogical sources

The six approved canonical documents remain in `content/cours.json` and `content/td1.json` through `content/td5.json`. The learning banks retain source pointers and hashes. New practice and hints are additive in `content/learning/paths.json` and `content/learning/hints.json`.

The source course PDF, TD PDFs, the private full-text course extraction and the referenced Math Academy Way PDF are not redistributed. Provenance and source citations remain where needed to audit the mathematical derivation. The private implementation requests, transfer identifiers and local authorization text are also excluded.

No executable builder references `authoring/official-course.txt`. The original learning-bank builder reads the canonical course JSON, authored specifications and existing source ledgers. The new practice builder reads its authored modules, canonical content and figures. Excluding the private text extraction therefore does not prevent the delivered app from running or the documented content pipeline from operating with its separately authorized MathReact runtime.

The learning policy is a transparent BACO implementation inspired by retrieval, spacing, interleaving, prerequisite review and guided practice. It is not Math Academy's proprietary algorithm, and the project does not claim a measured equivalence in educational effectiveness.
