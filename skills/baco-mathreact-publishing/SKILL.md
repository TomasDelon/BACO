---
name: baco-mathreact-publishing
description: Use when creating, rebuilding, rendering or integrating BACO HTML pages with the approved MathReact and React study controls, preserving offline rendering and shared styles.
---

# Publication MathReact des TD

Lire le [contrat BACO](../../references/project-contract.md), la démo approuvée et les sources effectives du site. Utiliser la bibliothèque MathReact authentique, pas une imitation. Le document est continu à l'écran et en français. L'état ouvert/fermé est local à la page ; aucune persistance ou compte n'est requis.

## Contrat de préservation éditoriale

Lire [le standard éditorial](../../references/editorial-standard.md). Le rendu ne doit ni réécrire les preuves ni convertir systématiquement une formule inline en display. Préserver les labels (i) :, (ii) :, la portée des quantificateurs, les opérateurs, les sous-objectifs, les colonnes `aligned` et les justifications sans parenthèses. Contrôler les équations à leur largeur effective : première expression sur la même ligne si lisible, patron décalé si nécessaire, séparation naturelle ou défilement local si le contenu reste large. Vérifier visuellement sans réduire les caractères.

## Sources et composants

- Source éditable Markdown et JSON `schemaVersion: 2`, avec plan visuel associé. L'API exacte est `authoring/document.schema.json` de la version réelle du runtime. Le JSON n'est pas du Markdown arbitraire ; les paragraphes utilisent le langage pris en charge (`$...$`, `\textbf{...}` etc.) et les équations utilisent le champ `tex` sans délimiteurs externes. Échapper les antislashs en JSON. Le Markdown de lecture utilise `**(1)**`, le JSON la commande `\textbf{(1)}` dans `source` ; inspecter le gras réel dans le navigateur.
- Réutiliser le Callout et les variantes officielles Définition, Théorème, Méthode, Algorithme, Notation, les badges carrés et SmartPowerLine. Définition verte, Théorème violette, Méthode terracotta, Algorithme slate #545B72. Les couleurs exactes, géométrie, fontes et contrastes dépendent des composants approuvés ; ne pas créer de nouvelles boîtes. Exemple et Attention sont en prose, sans badge ni cadre, labels bleu et rouge respectivement.
- Numéros de callouts générés automatiquement et indépendamment par type ; pas de `number` manuel sur un callout. Utiliser des IDs stables, les titres de section et d'exercice conservent leur propre numérotation. Un seul Sommaire généré à partir des sections et callouts structurels ; exclure preuves, corrections, remarques, exemples et Attention. Pas de couverture ni de Préambule artificiel.
- Les preuves de correction sont des callouts `kind: "proof"` avec ID stable `correction-...` comme dans la démo, puis transformées en `.td-correction`, `.td-solution`, `.td-correction-control` par l'extension étude. Le HTML visible contient le bouton « Correction », pas le titre numéroté « Démonstration ». Préserver toutes les questions, formules et justifications. Les contrôles React existants (`src/study.jsx`, `assets/study.css`, `assets/study.js`) assurent une ouverture indépendante, `aria-expanded`, `aria-controls` et Tout afficher/Tout masquer. Corrections fermées par défaut, y compris avant hydratation si possible ; tester l'état réel.
- Ne pas réintroduire la phrase de démonstration que l'utilisateur a supprimée. Provenance et rapports dans des fichiers séparés. Aucun style de l'ancien système clay-paper ou code couleur par ligne n'est à importer. Pas de réinvention du design validé.

## Chaîne de compilation

1. Vérifier l'accès au runtime MathReact Studio v1.3.0 / renderer 0.7.1 utilisé dans la démo, ou à une version ultérieure explicitement validée. Si disponible comme référence Library, récupérer les octets du kit exact, vérifier le SHA-256 enregistré du runtime, extraire prudemment avec les outils authentiques. Lire la skill MathReact Documents courante, son schéma, ses règles de design et le publisher. Ne pas supposer que les chemins d'une session passée existent.
2. Exécuter `node /chemin/runtime/authoring/cli.cjs doctor`. Préconditions : Node compatible, Python et modules nécessaires, XeLaTeX, Chromium et fonts exactes du runtime. Utiliser les scripts réels du kit, sans réinstaller arbitrairement des dépendances.
3. Écrire le JSON du TD, le Markdown éditable et `tdn.visual-plan.json` à côté du JSON (le plan couvre chaque callout conceptuel selon le schéma officiel). Avant compilation, passer les gates A/B.
4. Exécuter le publisher officiel, par exemple :

```sh
python3 /chemin/mathreact-documents/scripts/publish_course.py /chemin/content/td2.json /chemin/build/td2-base --runtime /chemin/runtime
```

Lire le reçu réel ; vérifier les étapes visual_coverage, doctor, build, browser_validate, content_reconcile et le statut complete/htmlValidated. Si le publisher ne passe pas, diagnostiquer la cause. Une navigation `file://` bloquée peut être remplacée par un chargement des mêmes octets en mémoire, dans une copie de travail du validateur ; documenter la modification, sans désactiver les contrôles. Ne pas annoncer un succès si aucune exécution réelle n'a eu lieu.

5. Pour une révision, ouvrir d'abord les scripts et composants de la version complète existante (`BACO_HTML_v1.0.0.zip`) et réutiliser son extension d'étude généralisée. Si l'on repart de la démo, appliquer l'extension d'étude à partir de `BACO_TD1_sources.zip`. ATTENTION : `enhance.cjs` de la démo était un fixture TD1, avec trois corrections et des repères fixes (`#matrices`, `#exo-3`, titre TD1). Il faut généraliser ces valeurs à l'inventaire réel du TD, et retirer la création de `.td-source-note` contenant la phrase rejetée. Préserver le DOM des composants MathReact, la liste ordonnée de `data-latex`, les ancres et la numérotation. Ne pas prétendre que la démo compile déjà tout TD sans adaptation. Faire cette évolution ciblée, sans redessiner le composant React.
6. Intégrer le document continu dans `tdN.html` en préservant l'enveloppe et les liens relatifs de la version complète, ou du starter pour une création initiale. Réutiliser la navigation et les contrôles partagés ; garder le site statique, sans dépendance réseau ou backend. Vérifier les licences avant publication publique, en particulier les assets et les polices embarquées. Les sources privées ne sont pas publiées.
7. Lancer les validations de `baco-quality-gates`, inspecter les vues mobile et desktop, ouvertes et fermées. Le script `scripts/check.py` du starter vérifiait initialement six JSON vides : adapter ce contrôle à des documents remplis (inventaire et liens), ne pas prendre un test devenu obsolète comme preuve de régression.

## Livraison

Fournir HTML, Markdown, JSON, plan visuel et un rapport de validation séparé. Garder le dernier HTML validé tant que le nouveau ne passe pas. Si le runtime, le navigateur ou les assets licites manquent, livrer les sources et signaler l'étape bloquée ; ne pas substituer une copie approximative ni fabriquer un reçu. Une validation de Chromium ne prouve pas que la prévisualisation ChatGPT ou l'impression fonctionne. La pagination A4 n'est pas un objectif de la V1. Ne publier sur GitHub qu'à la demande autorisée et après contrôle des droits et de la visibilité ; vérifier les liens réels, sans deviner une URL de déploiement.
