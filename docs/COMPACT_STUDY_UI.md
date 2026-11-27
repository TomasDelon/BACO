# BACO V2 · Révision d’interface compacte

Révision locale : compact-session-1. Le contenu et l’API restent en version 2.0.0.

## Contrat visuel

- Séance du jour et Remarque en bleu.
- Progression sur la même ligne, occupant l’espace disponible, sans séparateur.
- Une seule ligne de titre quand la largeur le permet ; une formule longue conserve
  son défilement local sur mobile plutôt qu’une réduction illisible.
- Callout de connaissance : titre, type et numéro canoniques sur le recto,
  corps ajouté au même élément à la révélation. Les cartes partielles ou
  partageant le même titre conservent leur cible explicite dans ce titre.
- Compréhension : question et réponse ordinaires, avec les fragments compilés.
- Exercice : énoncé, indice facultatif, correction, évaluations centrées.
- Pas de libellés redondants avant les réponses. Sources et notes facultatives
  restent disponibles dans des détails repliés.

## Architecture

`scripts/build_review_ui.py` extrait les en-têtes des callouts MathReact déjà
compilés et copie le contrôleur `src/review.js` en `assets/review.js`.
Il adapte les trois pages de navigation/étude et produit uniquement les
métadonnées du recto et les liens de prérequis. Le backend, les corrections,
les fragments MathReact, les IDs, le catalogue et la politique de planification
ne sont pas modifiés. Le petit contrôleur utilise les API existantes et
n’ajoute aucune dépendance de compilation ou de génération en cours d’étude.

Le compteur représente les réponses enregistrées dans la séance courante.
Les files sont actualisées après chaque sauvegarde. Les cartes à échéance
et les exercices à échéance alternent lorsque les deux files le permettent.
Les nouvelles cartes respectent l’admission décidée par le serveur. Les
suggestions de remédiation ne promeuvent que des cartes déjà admissibles.
Les indices utilisent les notions prérequises existantes ; ils ne constituent
pas une nouvelle banque de pas de démonstration rédigés. Aucun appel IA.

## Validation

63 tests unitaires existants, contrôle statique des neuf pages, syntaxe JS,
inventaire des 183 en-têtes et 126 groupes d’indices, puis dix contrôles
interactifs natifs Chrome dans une base temporaire. Les tests supplémentaires
vérifient l’expansion du même callout, l’équation de la définition 28,
la couleur et la géométrie de l’en-tête, les boutons centrés, la question de
compréhension sans callout, l’alternance d’items dus et l’évaluation assistée.
Voir `quality/ui/validation.json`. Les quinze gates du dossier `quality/v2/`
documentent la livraison originale, pas une nouvelle certification exhaustive
de tous les fragments sous cette interface. Aucune recompilation mathématique
n’a été nécessaire.
