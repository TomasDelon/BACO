# BACO

**Version 2.1.0.** Une application locale pour étudier les bases d’analyse convexe et l’optimisation : cours MathReact, cinq TD corrigés, cartes de rappel, questions de compréhension et parcours de pratique.

La séance fonctionne sans IA, sans abonnement et sans connexion Internet. Les réponses sont rédigées et compilées à l’avance. Les évaluations et l’historique restent dans un fichier personnel sur votre ordinateur, séparé du projet.

[Dépôt GitHub](https://github.com/TomasDelon/BACO) · [Téléchargements](https://github.com/TomasDelon/BACO/releases) · [Rapport de validation](VALIDATION.md)

## Quick start in English

Download `BACO_HTML_v2.1.0.zip` from [Releases](https://github.com/TomasDelon/BACO/releases/tag/v2.1.0), extract it, and open a terminal in the `BACO` folder. On Linux x86_64 with Python 3.11 to 3.14:

```sh
./setup-baco.sh
./start-baco.sh
```

Open **http://127.0.0.1:8765/** and select **Commencer ma séance**. Installation uses the bundled, hash-locked dependencies. Studying requires no network connection, AI account, Node or MathReact compiler. Keep the terminal open; `Ctrl+C` stops the server. Run the same launcher to resume later.

Alternatively, clone the repository and run those two commands:

```sh
git clone https://github.com/TomasDelon/BACO.git
cd BACO
```

Progress is stored separately in `~/.local/share/ensimag-baco/study.sqlite3`. Keep it outside the repository. Back up your data and keep the old application folder before updating. See [installation and update instructions](docs/INSTALL_AND_UPDATE.md).

## Télécharger et démarrer

1. Sur la page GitHub du projet, ouvrir **Releases**, puis télécharger `BACO_HTML_v2.1.0.zip`. Le fichier `.sha256` associé permet de vérifier le téléchargement.
2. Extraire le ZIP. Il contient un dossier `BACO`.
3. Dans un terminal ouvert dans ce dossier, lancer :

```sh
./setup-baco.sh
./start-baco.sh
```

Le navigateur s’ouvre sur **http://127.0.0.1:8765/**. Cliquer sur **Commencer ma séance**. Garder le terminal ouvert pendant l’étude ; `Ctrl+C` arrête le serveur. Relancer le même script pour retrouver la progression.

L’installation fournie cible **Linux x86_64, avec Python 3.11 à 3.14**. Les dépendances verrouillées sont incluses dans `wheelhouse/` et vérifiées par empreinte, sans téléchargement ni `sudo`. Le runtime MathReact, Node et XeLaTeX servent à reconstruire les documents ; ils ne sont pas nécessaires pour étudier les pages livrées.

Pour télécharger uniquement les sources depuis GitHub, utiliser **Code → Download ZIP**, extraire le dossier et lancer les mêmes commandes. Les pages compilées et les dépendances locales sont incluses. Le nom du dossier téléchargé par GitHub peut être différent de `BACO`.

Pour vérifier l’archive depuis le dossier contenant les deux fichiers téléchargés :

```sh
sha256sum -c BACO_HTML_v2.1.0.sha256
```

Si le port est déjà utilisé :

```sh
./start-baco.sh --port 8766
```

L’ouverture directe de `index.html` permet de lire le cours et les TD hors ligne, avec les corrections repliables. Pour enregistrer les réponses et utiliser les séances, passer par l’adresse locale du serveur.

## Étudier simplement

**Commencer ma séance** ouvre une séance enregistrée et reprenable. Elle donne priorité aux révisions arrivées à échéance, puis propose les prérequis utiles et les prochaines activités du parcours. Les cartes s’intercalent entre les étapes de pratique. La séance quotidienne est limitée à 12 éléments ; les autres révisions restent disponibles dans les pages dédiées.

Les connaissances apparaissent sous forme de callout, avec leur numéro, leur type et leur titre. La réponse complète s’ajoute dans le même callout. Les questions de compréhension restent de vraies questions en prose. Les exercices gardent leur énoncé et leur solution. La barre d’espace affiche la réponse ; les touches numériques sélectionnent une évaluation. Ces raccourcis restent inactifs pendant la saisie et sur les contrôles interactifs.

La section facultative **Mon parcours** permet de consulter la progression, de choisir un module, de faire un diagnostic bref ou de lancer un bilan cumulatif. Le diagnostic est facultatif. Les bilans portent sur des compétences déjà abordées. Une difficulté rencontrée pendant un bilan prépare un rappel ciblé pour une prochaine séance, sans interrompre le bilan.

### Dans les TD

Toutes les corrections commencent fermées. Le petit chevron à droite ouvre une correction indépendamment des autres. Le texte de la question reste sélectionnable. La question et sa correction partagent le même conteneur arrondi, sans retrait supplémentaire. Les sous-questions, les formules, les tableaux et les figures sont conservés. Le clavier et les petits écrans sont pris en charge ; à l’impression, les corrections s’ouvrent puis retrouvent leur état précédent.

Le point à gauche d’une question suit le cycle **non évalué → vert → orange → rouge → non évalué**. Il enregistre une évaluation manuelle, distincte d’une véritable tentative de révision. Retirer le point retire la question de la file de révision et conserve son historique. Une modification n’est affichée comme enregistrée qu’après confirmation du serveur.

### Dans un module

Chaque compétence possède une progression courte : **exemple résolu → pratique guidée → deux variantes indépendantes → transfert**. Des indices rédigés permettent de reprendre le raisonnement étape par étape. Les 126 unités de révision des TD disposent également de trois indices ciblés.

Un indice rend la tentative assistée. La lecture d’un exemple et la pratique guidée ne valent pas réussite autonome. Une base extérieure au cours peut apparaître comme référence préalable ; sa lecture n’enregistre aucun résultat de maîtrise.

Une réponse déjà révélée dans une autre séance, sans évaluation, reste une aide pour cette même question pendant la journée locale. Fermer la séance ou relancer le serveur ne l’efface pas. Une tentative réellement enregistrée prend en compte cette aide ; les répétitions de quelques minutes prévues par FSRS et les révisions du lendemain gardent ensuite leur fonctionnement normal.

Pour une réponse numérique ou un choix, le programme vérifie uniquement ce qui est effectivement vérifiable. Si une justification est demandée, il faut aussi la comparer aux points de contrôle de la correction. Une valeur exacte ne prouve pas que le raisonnement est correct. Les démonstrations restent explicitement autoévaluées.

## Les documents et le contenu

| Page | Usage |
|---|---|
| `index.html` | Accueil, séance du jour et parcours facultatif |
| `cours.html` | Cours, résultats, démonstrations et figures |
| `td1.html` | Calcul différentiel et matrices symétriques, 6 exercices |
| `td2.html` | Ensembles convexes, enveloppes et cônes, 12 exercices |
| `td3.html` | Fonctions convexes, 17 exercices |
| `td4.html` | Minimiseurs, optimalité et projections, 13 exercices |
| `td5.html` | Descente de gradient et convergence, 4 exercices |
| `flashcards.html` | Rappel, compréhension et séances du parcours |
| `revision.html` | Révision des questions déjà évaluées dans les TD |

La version 2.1 conserve les **283 cartes** et les **126 unités de révision**, correspondant aux 52 exercices originaux. Elle ajoute **24 modules**, **120 activités de pratique** et **378 indices de TD**. Les sources mathématiques approuvées du cours et des TD restent inchangées ; les nouveaux contenus se trouvent dans des fichiers séparés.

Les corrections sont des rédactions pédagogiques du projet, pas un corrigé officiel. Les PDF originaux du cours, le livre de référence et le runtime privé MathReact ne sont pas redistribués dans le dépôt ou l’archive.

## Progression et répétition espacée

La progression distingue plusieurs observations : découvrir un contenu, le pratiquer avec aide, réussir une tâche indépendamment et conserver cette réussite après un délai.

Deux tâches indépendantes distinctes réussies constituent un premier repère d’autonomie. Elles peuvent être faites le même jour, ce qui permet d’avancer. La consolidation durable demande ensuite des réussites sur plusieurs dates et une tâche de transfert. Ces repères sont des règles transparentes du projet, pas une mesure scientifique personnalisée. Une réussite sur un exercice avancé ne valide pas automatiquement ses prérequis.

Les cartes originales utilisent la vraie bibliothèque **FSRS 6.3.3**. La complexité intrinsèque d’une tâche reste distincte de la difficulté ressentie et de la stabilité observée.

| Complexité | Rétention cible des cartes | Plafond initial après réussite | Base des exercices et de la pratique |
|---|---:|---:|---:|
|1|90%|3 jours|3 jours|
|2|93%|2 jours|2 jours|
|3|95%|2 jours|2 jours|
|4|95%|2 jours|2 jours|
|5|95%|1 jour|1 jour|

Les étapes d’apprentissage et de réapprentissage en minutes restent celles de FSRS. Le plafond ne constitue donc pas une durée minimale. Les réussites réellement espacées permettent un allongement ; une réussite précoce ne repousse pas une échéance déjà plus proche et ne suffit pas à augmenter le palier. Les exercices conservent le plafond de 90 jours. La pratique ajoutée applique également des intervalles prudents liés à la complexité ; les tentatives fausses ou assistées reviennent à un délai court.

Le quota initial est de 15 nouvelles cartes par jour, partagé entre rappel et compréhension. Le parcours quotidien introduit au plus un nouveau module par jour. Une séance de pratique choisie explicitement permet de travailler un module particulier. Aucun résultat n’est créé par la simple consultation d’une page.

Ces choix s’appuient sur les principes de récupération, de progression, d’espacement, d’entrelacement et de remédiation étudiés dans *The Math Academy Way*. BACO ne reproduit pas l’algorithme propriétaire de Math Academy et n’a pas mesuré son efficacité pédagogique sur un échantillon d’étudiants.

## Données personnelles, sauvegarde et mise à jour

Le fichier de progression se trouve par défaut ici :

```text
~/.local/share/ensimag-baco/study.sqlite3
```

`XDG_DATA_HOME` peut remplacer `~/.local/share`. `BACO_DATA_DIR` permet de choisir un autre dossier, toujours **hors du projet**. Les événements sont horodatés en UTC ; les journées d’étude utilisent `Europe/Paris`.

Le navigateur ne conserve aucune progression dans localStorage, sessionStorage, IndexedDB ou des cookies. Il peut être fermé et rouvert : les séances et les résultats restent dans SQLite. La version 2.1 ajoute des tables sans modifier les évaluations et les échéances antérieures. Une sauvegarde cohérente est créée avant migration.

Depuis le dossier BACO :

```sh
.venv/bin/python -m server.cli verify
.venv/bin/python -m server.cli backup
.venv/bin/python -m server.cli export --output /chemin/nouveau-export-baco.json
```

Les sauvegardes sont placées dans le sous-dossier `backups/` du dossier personnel. Les exports contiennent des informations personnelles : les garder hors du dépôt public.

Pour restaurer vers un fichier neuf, sans écraser une base existante :

```sh
.venv/bin/python -m server.cli restore --from /chemin/sauvegarde.sqlite3 --output /chemin/nouveau-dossier/study.sqlite3
```

Puis lancer avec ce dossier :

```sh
BACO_DATA_DIR=/chemin/nouveau-dossier ./start-baco.sh
```

Pour mettre à jour le programme : arrêter le serveur, sauvegarder les données, conserver le dossier de l’ancienne version, extraire la nouvelle version dans un autre dossier, puis lancer son script. Garder le même dossier de données personnelles. Lire [les instructions de mise à jour](docs/INSTALL_AND_UPDATE.md) pour le retour à une version antérieure.

Pour ajuster le nombre de nouvelles cartes :

```sh
.venv/bin/python -m server.cli settings --new-limit 10
```

## Sources et reconstruction

| Emplacement | Contenu |
|---|---|
| `content/*.json`, `content/*.md`, `content/figures/` | Sources MathReact originales et figures |
| `content/learning/catalog.json` | Notions, compétences et prérequis |
| `content/learning/cards.json`, `questions.json`, `id-registry.json` | Banque originale et identités stables |
| `content/learning/paths.json`, `hints.json` | Modules, activités et indices ajoutés |
| `authoring/adaptive/` | Textes éditables et assemblage du nouveau contenu |
| `src/`, `assets/` | Contrôles, styles et fragments compilés |
| `server/`, `migrations/` | Application locale, persistance et planification |
| `skills/`, `references/` | Règles rédactionnelles et références du projet |
| `tests/`, `quality/v2.1/` | Tests et preuves propres à la version 2.1 |

Les réponses utilisent des fragments compilés avec le véritable moteur MathReact. L’application ne génère pas de mathématiques à l’exécution. Pour reconstruire les sources, utiliser le runtime autorisé **MathReact Studio 1.3.0, renderer 0.7.1**, avec Node, Python, XeLaTeX et Chromium disponibles. Les instructions exactes des scripts se consultent avec `--help`.

Vérifications principales, depuis un environnement de développement préparé :

```sh
python3 scripts/validate_learning.py --rendered
python3 scripts/check.py
.venv/bin/python -m unittest discover -s tests -p 'test_*.py' -v
.venv/bin/python tests/full_corpus_update.py
```

Les tests de navigateur utilisent toujours des données temporaires :

```sh
BACO_ADAPTIVE_UI=1 MATHREACT_RUNTIME=/chemin/MathReact MATHREACT_CHROMIUM=/chemin/chrome \
  .venv/bin/python tests/run_browser.py --script tests/adaptive_ui.cjs --port 18776

BACO_ADAPTIVE_UI=1 MATHREACT_RUNTIME=/chemin/MathReact MATHREACT_CHROMIUM=/chemin/chrome \
  .venv/bin/python tests/run_browser.py --script tests/adaptive_fragments.cjs --port 18777
```

Le rapport [VALIDATION.md](VALIDATION.md) distingue les résultats de la version 2.1 des preuves historiques de la version 2.0. Un test de rendu ne constitue pas une preuve de validité mathématique. Les limitations et les vérifications encore nécessaires sont indiquées dans le rapport courant.

## Notices

Les dépendances, polices et composants conservent leurs notices dans `licenses/`. Le composant de questions repliables provient du kit fourni et validé pour ce projet ; sa provenance et les adaptations sont documentées séparément. Aucun service cloud, compte utilisateur, système de points ou tutorat IA n’est nécessaire pour étudier.

Les [notices et sources](docs/THIRD_PARTY_AND_SOURCES.md) précisent les dépendances, le runtime MathReact nécessaire à la reconstruction et les documents privés exclus. Cette publication n’attribue aucune nouvelle licence globale au cours ou aux composants.
