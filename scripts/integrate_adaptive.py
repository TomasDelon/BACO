#!/usr/bin/env python3
"""Install additive study controls without rebuilding approved mathematics."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]

def main():
    shutil.copyfile(ROOT/'src/adaptive.js', ROOT/'assets/adaptive.js')
    for name in ['index', 'flashcards']:
        p = ROOT/(name+'.html')
        raw = p.read_text()
        css = '<link rel="stylesheet" href="assets/adaptive.css" id="baco-adaptive-style">'
        js = '<script src="assets/adaptive.js" defer="" id="baco-adaptive-script"></script>'
        # MathReact embeds trusted JavaScript containing HTML strings. Inject
        # only at the final real closing tags, never at matching script text.
        raw = raw.replace(css, '').replace(js, '')
        before, after = raw.rsplit('</head>', 1)
        raw = before+css+'</head>'+after
        before, after = raw.rsplit('</body>', 1)
        raw = before+js+'</body>'+after
        if name == 'index' and 'id="baco-pathway"' not in raw:
            marker = '<div id="baco-home-counts">'
            assert raw.count(marker) == 1
            raw = raw.replace(marker, '<div id="baco-pathway"></div>'+marker)
        p.write_text(raw)
    print('Adaptive controls integrated, original mathematical content preserved.')

if __name__ == '__main__':
    main()
