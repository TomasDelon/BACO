# Matrice de provenance

Corpus : `Mathematical_Skills_Sources.zip` ; 82 entrées vérifiées par SHA-256 et taille contre le manifest. Les décisions ci-dessous concernent le projet BACO, non une modification des originaux. Les quatre extraits de composants sont des références partielles, pas les skills intégrales. Les sources de révision et les variantes sont prises en compte pour décider de leur périmètre, non exécutées automatiquement.

| N° | Source | Destination | Décision | Adaptation |
|---:|---|---|---|---|
| 1 | Rigorous mathematical writing v2 | baco-rigorous-corrections | Adopté | Introduction des objets, enchaînement linéaire, justifications et économie de rédaction. |
| 2 | Compact statement formalization v3 | baco-course-callouts | Adopté | Formalisation compacte des rappels et du cadre, pas réécriture de l’énoncé privé. |
| 3 | Rigorous mathematical writing (system edition) | baco-rigorous-corrections | Comparé | Version système : conserver les principes communs ; v2 prioritaire pour la rédaction. |
| 4 | Compact statement formalization (system edition) | baco-course-callouts | Comparé | Version système : conserver les informations, limiter les notations nouvelles. |
| 5 | Principes de rédaction mathématique | baco-rigorous-corrections | Adapté | Soit/Posons, quantificateurs et distinction entre implication formelle et prose. |
| 6 | LearnHarness: proof coach | baco-rigorous-corrections | Adapté | Premier défaut réel et correction minimale d’une tentative. |
| 7 | Result verification | baco-quality-gates | Adopté | Vérifications indépendantes des hypothèses, logique, cohérence et résultat. |
| 8 | Result verification (alternate edition) | baco-quality-gates | Comparé | Même distinction vérification/preuve ; pas de rubriques visibles systématiques. |
| 9 | Course generation, standard style | baco-course-callouts | Adapté | Rappels utiles aux exercices, ordre par prérequis ; ne pas créer un cours entier dans chaque TD. |
| 10 | Course generation, standard style (alternate edition) | baco-course-callouts | Comparé | Version alternative : unités formelles compactes ; adaptation au format approuvé. |
| 11 | Definition & theorem extraction | baco-course-callouts | Adopté | Atomicité des DEF/THM/MTH, titres fonctionnels et statut des résultats. |
| 12 | Rigorous mathematical course authoring | baco-course-callouts / baco-quality-gates | Adopté | Séparation des objets, hypothèses, registre et validation indépendante. |
| 13 | Editorial & notation conventions | baco-course-callouts / baco-mathreact-publishing | Adapté | Énoncés, notations et compteurs ; ne pas reprendre les particularités PS1. |
| 14 | MathDocs authoring | baco-mathreact-publishing | Adapté | Composants existants et numéros de questions en gras ; pas de compilation PDF imposée. |
| 15 | MathDocs design & callouts | baco-mathreact-publishing | Adopté | Composants, palette, badges, Powerline, sommaire, prose Exemple/Attention. |
| 16 | Mathematical callouts | baco-mathreact-publishing | Adapté | Cohérence sémantique et visuelle ; pas de rendu natif chat à la place de React. |
| 17 | Theorem, proof & draft | baco-mathreact-publishing / baco-pedagogical-design | Adapté | Preuve cachée et séparation du brouillon ; pas de nouveau widget imposé. |
| 18 | Bertault-style pedagogy | baco-course-callouts / baco-pedagogical-design | Adopté | Cadre, intuition ciblée, première action et avertissement au point de danger. |
| 19 | Course compression | baco-course-callouts | Adapté | Conserver la structure mathématique ; enlever seulement le bruit et les répétitions. |
| 20 | Course plan builder | baco-td-workflow / baco-course-callouts | Adapté | Plan par thèmes de groupes consécutifs sans renuméroter les exercices. |
| 21 | Course quality audit | baco-quality-gates | Adopté | Audit de fidélité, structure, rédaction et gravité des erreurs. |
| 22 | Course source audit | baco-source-fidelity | Adopté | Hiérarchie des sources et vérification des passages exacts. |
| 23 | Course validation gates | baco-quality-gates | Adopté | Gates distinctes de contenu, structure, rendu et usage. |
| 24 | Dependency graph construction | baco-course-callouts | Adopté | Prérequis réels, ordre d’introduction et absence de dépendance circulaire. |
| 25 | LearnHarness: course sources | baco-source-fidelity | Adopté | Ancrage aux PDF réels, provenance et ambiguïtés signalées. |
| 26 | Mathematical audit | baco-quality-gates | Adapté | Vérifier cadre, objets, conditions ; ne pas transposer les exemples PS1. |
| 27 | MathReact authoring API | baco-mathreact-publishing | Adopté | API JSON v2 réelle, échappements, compteurs, images et contrôles. |
| 28 | PS1 mathematical writing profile | baco-course-callouts | Hors domaine | Exemple PS1 ; conserver uniquement la distinction du profil spécifique. |
| 29 | Source fidelity | baco-source-fidelity | Adopté | Ledger et modifications traçables, sources vs ajouts. |
| 30 | TD correction generation | baco-td-workflow / baco-rigorous-corrections | Adapté | Pipeline énoncé, analyse, correction, vérification, morale ; analyse non visible systématiquement. |
| 31 | TD correction generation (alternate edition) | baco-td-workflow / baco-rigorous-corrections | Comparé | Variante du pipeline ; pas de redondance d’énoncé dans la page. |
| 32 | Principes de correction mathématique | baco-rigorous-corrections / baco-pedagogical-design | Adapté | Justifications latérales, cohérence, leçon transférable ; palette historique écartée. |
| 33 | Adaptive mathematical exercise | baco-pedagogical-design | Différé | Éditeur de micro-exercices et confiance : pas de nouvelle fonctionnalité V1. |
| 34 | Classical method extraction | baco-rigorous-corrections / baco-pedagogical-design | Adapté | Signal, premier geste, méthode et vérification, sans banque autonome. |
| 35 | Corrected solution analysis | baco-rigorous-corrections / baco-quality-gates | Adapté | Décomposer et vérifier la solution existante, extraire la structure utile. |
| 36 | Exercise moral extraction | baco-pedagogical-design | Adopté | Morale courte uniquement si vraiment transférable. |
| 37 | Exercise pattern extraction | baco-pedagogical-design | Adapté | Reconnaître les familles pour le choix des rappels ; pas de base de patterns V1. |
| 38 | Problem method analysis | baco-rigorous-corrections | Adopté | Comparer les méthodes sans spoiler, choisir la plus naturelle et sûre. |
| 39 | Study exercise generation | baco-pedagogical-design | Différé | Exercices supplémentaires progressifs uniquement sur demande ultérieure. |
| 40 | Classical method extraction (alternate edition) | baco-rigorous-corrections / baco-pedagogical-design | Comparé | Variante méthode : premier geste et reconnaissance, pas de duplication. |
| 41 | Exercise moral extraction (alternate edition) | baco-pedagogical-design | Comparé | Variante morale : pas de leçon artificielle. |
| 42 | Problem method analysis (alternate edition) | baco-rigorous-corrections | Comparé | Variante analyse : distinguer aide et solution. |
| 43 | Super Pedagogy | baco-pedagogical-design | Adopté | Exactitude, minimum suffisant, effort autonome, transfert et respect de l’intention. |
| 44 | LearnHarness: math tutor | baco-pedagogical-design / baco-rigorous-corrections | Adapté | Distinguer indice, correction et pratique indépendante. |
| 45 | LearnHarness: prerequisite diagnosis | baco-course-callouts / baco-pedagogical-design | Adapté | Identifier les prérequis ; ne pas supposer maîtrise ou créer un graphe public. |
| 46 | LearnHarness: study setup | baco-td-workflow | Différé | Organisation du tutorat et stockage de progression non nécessaires au site. |
| 47 | Mathematics skill router | baco-td-workflow | Adopté | Chaîne minimale de skills selon la demande. |
| 48 | Verified TL pedagogy v1.0 | baco-source-fidelity / baco-pedagogical-design | Adapté | Vérification préalable et séparation de l’indice ; retirer les spécificités TL. |
| 49 | Verified TL pedagogy v1.1 | baco-rigorous-corrections / baco-quality-gates | Adapté | Chercher la contradiction de sa propre critique ; pas de tests inventés. |
| 50 | Authentic MathReact publishing | baco-mathreact-publishing | Adopté | Compiler via le publisher authentique et conserver les preuves de validation. |
| 51 | Extending the React library | baco-mathreact-publishing | Conditionnel | Scènes React nouvelles seulement si nécessaires ; réutiliser le moteur réel. |
| 52 | LearnHarness: visual math | baco-pedagogical-design | Adopté | Figure au service d’une étape inférentielle, jamais décorative. |
| 53 | Manim storyboard generation | baco-pedagogical-design | Conditionnel | Scénariser une visualisation exacte si utile ; pas de vidéo obligatoire. |
| 54 | Markdown course to HTML/CSS | baco-mathreact-publishing | Adapté | Préserver les maths et les liens ; ancien thème HTML remplacé par MathReact. |
| 55 | Mathematical figures | baco-pedagogical-design / baco-mathreact-publishing | Conditionnel | Utiliser les recettes uniquement quand elles correspondent au modèle réel. |
| 56 | Mathematical image prompts | baco-pedagogical-design | Adapté | Exclure l’image générative pour les diagrammes qui exigent l’exactitude. |
| 57 | MathReact documents | baco-mathreact-publishing | Adopté | Runtime vérifié, source v2, plan visuel et publisher authentique. |
| 58 | MathReact sandbox limits | baco-mathreact-publishing | Adopté | Limites du sandbox et distinction exécution navigateur/aperçu chat. |
| 59 | MathWalk proof stages | baco-pedagogical-design | Conditionnel | Progression de preuve comme principe ; pas de widget MathWalk ajouté en V1. |
| 60 | PS1 example guide | baco-mathreact-publishing | Hors domaine | PS1 seulement comme exemple de compilation, pas comme programme BACO. |
| 61 | Source conversion | baco-mathreact-publishing / baco-source-fidelity | Adapté | Conversion contrôlée, pas de récupération automatique de preuves. |
| 62 | Visual authoring | baco-pedagogical-design | Adopté | Décision visuelle par concept avec justification et vérification. |
| 63 | Visual design consistency | baco-mathreact-publishing / baco-quality-gates | Adapté | Audit visuel et cohérence ; palette BACO approuvée remplace le thème ancien. |
| 64 | Visualization router | baco-pedagogical-design | Adapté | Choisir le média par utilité et exactitude, y compris absence de figure. |
| 65 | Anki card design | baco-pedagogical-design | Différé | Flashcards et design Anki hors V1. |
| 66 | Assessment pattern analysis | baco-pedagogical-design | Différé | Analyse des fréquences d’examen uniquement sur demande ; pas de prédiction gratuite. |
| 67 | Error bank update | baco-quality-gates / baco-pedagogical-design | Adapté | Pièges concrets, cause et bon réflexe ; pas de banque persistante imposée. |
| 68 | LearnHarness: review and retention | baco-pedagogical-design | Différé | Répétition espacée et suivi individuel hors V1. |
| 69 | Markdown to Anki flashcards | baco-pedagogical-design | Différé | Conversion en flashcards ultérieurement. |
| 70 | Method bank update | baco-pedagogical-design | Adapté | Méthode transférable et contrôle ; pas de fichier de banque imposé. |
| 71 | Moral bank update | baco-pedagogical-design | Adapté | Leçon spécifique et réutilisable ; pas de stockage automatique. |
| 72 | Assessment pattern analysis (alternate edition) | baco-pedagogical-design | Différé | Variante d’analyse des examens ; même restriction. |
| 73 | Algebra notation conventions v2 | baco-course-callouts / baco-rigorous-corrections | Adapté | Principes de cohérence de notation ; les conventions ALG4 non transférables ne sont pas importées. |
| 74 | Analysis of Bertault’s teaching style | baco-course-callouts / baco-pedagogical-design | Adopté | Rendre la rigueur lisible, cadre avant notion, exemples discriminants. |
| 75 | Halmos: mathematical writing | baco-rigorous-corrections | Adapté | Organisation, notation utile, argument direct, élimination du bruit. |
| 76 | Knuth: mathematical writing | baco-rigorous-corrections / baco-course-callouts | Adapté | Théorèmes autonomes, lisibilité des phrases, formules structurées. |
| 77 | Lamport: structured proofs | baco-rigorous-corrections / baco-quality-gates | Adapté | Vérifier la hiérarchie logique et les chaînes annotées, sans numérotation de preuve excessive. |
| 78 | MIT: worked examples | baco-pedagogical-design | Adapté | Exemples résolus, explication du pourquoi, retrait de l’aide par les corrections repliables. |
| 79 | Petit manuel de rédaction | baco-rigorous-corrections | Adopté | Introduire les objets, respecter les articulations et le français mathématique. |
| 80 | Poonen: mathematical writing | baco-rigorous-corrections / baco-quality-gates | Adopté | Justifier les étapes non triviales, rendre les hypothèses et quantificateurs visibles. |
| 81 | Rosenshine: instruction principles | baco-pedagogical-design | Adapté | Rappels courts, petits pas, exemples et tentative indépendante. |
| 82 | Stanford CS103: proofs | baco-rigorous-corrections / baco-quality-gates | Adapté | Repères logiques, deux sens d’équivalence, détail proportionné et pas de fausse évidence. |
