# Contrat BACO v1.1.0

## Périmètre

Projet : Bases d'analyse convexe et optimisation, Ensimag, année 2026–2027. Public visé : étudiant de première année du cycle ingénieur. Documents pédagogiques en français. L'architecture V1 reste volontairement simple : `index.html`, `cours.html`, `td1.html` à `td5.html`, ressources partagées, React et MathReact. Pas de flashcards, compte, API, base de données, moteur de progression, nouvelles pages ou serveur applicatif. Le nom `ENSIMAG-BACO` est une proposition, pas la preuve d'un dépôt existant.

## Sources à retrouver au début de chaque travail

L'archive fournie dans le projet est `[26-27] Bases d'analyse convexe et optimisation.zip`. Entrées vérifiées dans son inventaire : `Cours/lectures_temp.pdf` et `TD/TD1.pdf` à `TD/TD5.pdf`, sous le répertoire racine de l'archive. Lire les pages réellement concernées avant toute rédaction. Si des versions plus récentes sont explicitement fournies, consigner leur priorité. Ne pas deviner les contenus ou les nombres d'exercices à partir des noms de fichiers.

Référence de design validée : `BACO_TD1_demo.html` et `BACO_TD1_sources.zip` (exercices 1 à 3 de TD1), avec corrections utilisateur suivantes : numéros de questions toujours en gras ; supprimer la phrase « Démonstration · exercices 1 à 3 du TD 1. Rappels adaptés du polycopié BACO, chapitre 1. Corrections rédigées pour cette fiche. » ; préférer des énoncés formels compacts, alignés et lisibles dans tous les callouts. Le prototype d'origine n'intègre pas encore toutes ces corrections ; les appliquer dans toute nouvelle livraison. `BACO-starter.zip` contient les sept pages et les sources/ressources de départ. Ne pas traiter le prototype comme corrigé officiel.

## Standard de rédaction approuvé

Lire [le standard éditorial v1.1](editorial-standard.md) avant de rédiger ou réviser les mathématiques. Le modèle d'hyperplan approuvé et ses conventions remplacent les formulations concurrentes des anciennes skills. La compression ne supprime jamais une justification essentielle ou la phrase qui explique le but d'une transformation. Le standard s'applique aussi aux démonstrations du cours et aux rappels. [Fondements pédagogiques et provenance](pedagogical-foundations.md).

## Priorité des décisions

1. Exactitude et contraintes de l'énoncé du TD effectivement demandé.
2. Cours officiel BACO pour les définitions, hypothèses, notations et résultats utilisables ; corrigé officiel authentifié pour les méthodes, s'il est disponible.
3. Consignes explicites actuelles de l'utilisateur et design TD1 approuvé, qui gouvernent la pédagogie et la présentation, sans modifier la vérité mathématique.
4. Ces skills BACO et la documentation du runtime MathReact réel.
5. Anciennes skills générales et références externes pour les idées de rédaction, pas pour substituer le programme, la palette ou le format du projet.

En cas de conflit mathématique entre énoncé et cours, ne pas corriger silencieusement : noter les deux passages et bloquer le résultat concerné jusqu'à résolution. Une identité standard ou un lemme hors cours peut être démontré sur place avec les acquis autorisés ; une extension non autorisée est séparée ou omise. Ne jamais présenter une correction originale comme celle de l'enseignant.

## Contrat de lecture

Un document de TD suit l'ordre de la feuille. Avant un groupe d'exercices, placer les seuls rappels qui facilitent réellement leur résolution. Alterner rappels puis exercices ; une transition n'est ajoutée que si utile. Chaque exercice garde son numéro, son énoncé et toutes ses sous-questions. Chaque correction est unique, indépendante, fermée par défaut ; l'analyse, les résultats, les variantes et les morales qui dévoilent le résultat sont à l'intérieur. Ne pas imposer une seconde copie intégrale de l'énoncé, un tableau de contrôle ou un bloc de méthode pour chaque exercice. Les notes internes de provenance et d'audit sont conservées à part. Le public reçoit les références utiles, sans paragraphes administratifs de fabrication.

## Diffusion publique

Le site est prévu pour GitHub Pages. Les sources pédagogiques originales et les PDFs restent privés sauf droits/licence ou autorisation de diffusion établis. La fidélité de l'énoncé en copie privée n'implique pas le droit de le reproduire intégralement en public. Si les droits ne sont pas établis, publier une reformulation originale conservant données, hypothèses et questions, identifiée comme telle, avec une référence autorisée ; ne pas déposer le fichier privé ni le registre contenant des chemins ou liens privés. Vérifier les licences des assets et des dépendances embarqués. Pas de secrets, compilateur privé, données de tiers, fichiers de police autonomes ni redistribution non autorisée de police. Ne pas créer un dépôt, modifier la visibilité, activer Pages, committer ni pousser simplement parce qu'une skill est exécutée ; suivre la demande effective et vérifier le résultat.
