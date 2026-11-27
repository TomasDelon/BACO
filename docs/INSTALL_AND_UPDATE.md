# Installation et mise à jour de BACO 2.1

## Première installation

Télécharger l’archive de la release GitHub, la comparer à son fichier SHA-256, puis extraire le dossier `BACO`. Sur Linux x86_64, avec Python 3.11 à 3.14 :

```sh
cd /chemin/BACO
./setup-baco.sh
./start-baco.sh
```

Le script installe uniquement les roues Python verrouillées fournies dans le projet. Il ne requiert ni accès réseau ni privilèges administrateur. Le navigateur s’ouvre après disponibilité du serveur local. Le terminal doit rester ouvert.

## Données existantes

Le code est remplaçable. Le fichier `study.sqlite3` est personnel et reste dans un autre dossier, par défaut `~/.local/share/ensimag-baco/`. Ne pas le copier dans le dépôt GitHub.

Avant une mise à jour, depuis l’ancienne version :

```sh
.venv/bin/python -m server.cli verify
.venv/bin/python -m server.cli backup
```

Arrêter ensuite le serveur avec `Ctrl+C`. Conserver le dossier de code de l’ancienne version. Extraire la nouvelle archive dans un dossier distinct et lancer son script. La mise à jour de schéma 1 à schéma 2 est additive et sauvegardée avant écriture. Les évaluations, les notes, les historiques et les échéances existantes sont conservés.

## Retour à l’ancienne version

Une application 2.0 ne doit pas ouvrir directement une base déjà migrée au schéma 2. Conserver la base actuelle et ses fichiers associés. Pour revenir temporairement à 2.0, restaurer une sauvegarde datant d’avant la migration vers un **nouveau dossier** et indiquer ce dossier au lanceur de l’ancienne version. Ne jamais écraser la base plus récente.

```sh
.venv/bin/python -m server.cli restore --from /chemin/avant-migration.sqlite3 --output /chemin/restauration-separee/study.sqlite3
BACO_DATA_DIR=/chemin/restauration-separee /chemin/BACO-ancienne-version/start-baco.sh
```

Les tentatives effectuées après la sauvegarde restent dans la base plus récente. Il n’existe pas de fusion automatique de deux historiques divergents. Choisir ensuite explicitement la base à utiliser.

## Vérifier une installation

```sh
.venv/bin/python -m server.cli verify
```

La réponse attendue contient `integrity_check: ok`, aucune erreur de clé étrangère et `schema_version:2`. Le fichier `MANIFEST.json` décrit les fichiers de la release ; `MANIFEST.sha256` permet de vérifier leurs empreintes :

```sh
sha256sum -c MANIFEST.sha256
```

Les scripts de tests utilisent leurs propres répertoires temporaires et des ports 187xx. Ne jamais leur donner le dossier de données personnel. Les tests adaptatifs refusent un dossier de données fourni manuellement.

## Publication publique

Le dépôt et l’archive contiennent le code, les pages compilées, les contenus pédagogiques éditables, les dépendances verrouillées et les preuves de validation transportables. Ils excluent les bases personnelles, les sauvegardes, les exports d’étudiant, les clés, les environnements locaux, les PDF sources privés et le runtime privé MathReact.

L’application complète fonctionne localement. GitHub Pages ne fournit pas le serveur SQLite ; une publication statique permet seulement la lecture des documents. Le dépôt public n’active aucune synchronisation des résultats personnels.
