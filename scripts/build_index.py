from pathlib import Path
import re
import html
import os

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site' if (ROOT / 'site/assets').is_dir() else ROOT
OUTPUT = Path(os.environ.get('BACO_INDEX_OUTPUT', str(SITE/'index.html')))
base = (ROOT / 'build/td1.html').read_text()
font_css = '\n'.join(re.findall(r'@font-face\s*\{[^}]*\}', base))
assert font_css, 'Use the verified MathReact output to preserve the approved fonts.'
css = font_css + '\n' + (SITE/'assets/site.css').read_text() + '\n' + (SITE/'assets/study.css').read_text()
pages = [
    ('cours', 'Cours', 'Les quatre chapitres, définitions, théorèmes et démonstrations.', '4 chapitres'),
    ('td1', 'TD 1', 'Calcul différentiel et matrices symétriques.', '6 exercices'),
    ('td2', 'TD 2', 'Ensembles convexes, enveloppes et cônes.', '12 exercices'),
    ('td3', 'TD 3', 'Fonctions convexes et critères différentiels.', '17 exercices'),
    ('td4', 'TD 4', 'Minimiseurs, conditions d’optimalité et projections.', '13 exercices'),
    ('td5', 'TD 5', 'Descente de gradient, pas et convergence.', '4 exercices'),
]
nav = [('index','Accueil')] + [(p,t) for p,t,_,_ in pages]
links = '\n'.join(f'<a href="{p}.html"'+(' aria-current="page"' if p=='index' else '')+f'>{t}</a>' for p,t in nav)
rows = '\n'.join(f'<a class="document-link" href="{p}.html"><span class="document-label"><span class="document-name">{html.escape(t)}</span><span class="document-description">{html.escape(d)}</span></span><span class="document-count">{c}</span><span class="document-arrow" aria-hidden="true">›</span></a>' for p,t,d,c in pages)
out = f'''<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Accueil | BACO</title>
  <meta name="description" content="Cours et cinq travaux dirigés corrigés de Bases d’analyse convexe et optimisation.">
  <style>{css}</style>
</head>
<body>
  <a class="site-skip" href="#main">Aller au contenu</a>
  <header class="site-header"><nav class="site-nav" aria-label="Navigation principale">{links}</nav></header>
  <main class="site-document" id="main" tabindex="-1">
    <header class="td-masthead">
      <p class="td-kicker">ENSIMAG · 1A · BACO</p>
      <h1 class="td-document-title">Bases d’analyse convexe et optimisation</h1>
    </header>
    <p class="site-intro">Le cours et les cinq TD corrigés. Chaque correction s’ouvre séparément pour vous laisser chercher avant de lire la solution.</p>
    <nav class="document-links" aria-label="Documents">{rows}</nav>
  </main>
</body>
</html>
'''
OUTPUT.parent.mkdir(parents=True,exist_ok=True)
OUTPUT.write_text(out)
print('index.html: six document links, approved embedded fonts, no external requests.')
