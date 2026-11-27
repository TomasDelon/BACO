---
name: baco-quality-gates
description: Use when auditing a BACO correction or course reminder, reviewing source fidelity, detecting mathematical and LaTeX errors, validating MathReact HTML, or deciding whether a TD is ready for delivery.
---

# Audit indépendant des corrections BACO

Une preuve correcte, une belle page et une compilation réussie sont trois propriétés distinctes. Une correction prête à livrer les réunit et respecte les sources. Pour un contrôle local en chat, utiliser uniquement les gates adaptées et ne pas exiger une compilation.

## Gate A : fidélité et couverture

Comparer l'inventaire au TD réel : nombre et ordre d'exercices, questions, hypothèses, indications, figures, cas particuliers, renvois. Chaque question sélectionnée possède une correction complète ou un statut explicite bloqué. Comparer chaque rappel aux pages du cours, vérifier sa place et la définition préalable de ses notations. Séparer SOURCE, DERIVED, EXTERNAL et OPEN QUESTION. Tout écart de formulation mathématique est justifié dans le registre, pas masqué.

## Gate B : vérité et rédaction

Relire indépendamment chaque solution à partir de l'énoncé, sans supposer la réponse existante correcte. Vérifier d'abord la cible, puis les hypothèses de chaque résultat invoqué, la validité de chaque transformation, les quantificateurs, les deux sens d'une équivalence, l'existence/atteinte, les cas limites et la conclusion. Contrôler dimensions, transposées, signes, domaines, égalités et dépendances entre sous-questions. Tester une contre-hypothèse ou un exemple simple s'il peut révéler une erreur ; une vérification symbolique/numérique est un contrôle supplémentaire, pas une preuve générale.

Pour BACO, chercher notamment les confusions : jacobienne vs différentielle ; gradient ligne vs colonne ; positivité stricte vs large ; Hessienne et régularité ; strictement convexe vs fortement convexe ; infimum vs minimum ; stationnaire vs optimal ; conditions nécessaires vs suffisantes. Vérifier ces distinctions d'après le cours, pas en inventant un résultat hors programme.

Relire à vitesse normale : les introductions « Soit » sont correctes, les variables liées ne changent pas de rôle, les formules parallèles sont alignées, le raisonnement est linéaire, les justifications se trouvent près des étapes, le français est naturel, le rappel n'est pas un paragraphe redondant. Les numéros de toutes les questions sont en gras. Une étape n'est conservée que si elle apporte une information, une justification ou une intuition. Aucune suppression de contenu indispensable.

### Gate B2 : pédagogie et raffinement

Appliquer [le standard éditorial v1.1](../../references/editorial-standard.md). Pour chaque question, contrôler séparément :

1. Le premier geste est justifié par un résultat précis du cours ou un acquis antérieur ; la spécialisation est visible et les constructions auxiliaires ont une origine.
2. Le but des calculs non immédiats est annoncé. La preuve se lit en sous-objectifs naturels, sans rubriques systématiques.
3. Les hypothèses simples et introductions courtes sont inline. Les conditions réutilisées sont nommées une fois si cela réduit la répétition. Le témoin existentiel n'est pas réintroduit inutilement.
4. Les chaînes ont un sens logique exact et des colonnes cohérentes ; premier opérateur sur la ligne initiale si possible ; commentaires à droite sans parenthèses. Une nouvelle quantité ne prolonge pas artificiellement une chaîne.
5. La compression ne fait disparaître aucun acquis, domaine, justification, condition de réversibilité ou conclusion utile. Les étapes routinières peuvent être regroupées ; les nouveautés doivent rester reconstruisibles.

Classer comme MAJEUR un premier geste décisif inexpliqué, un sous-objectif supprimé qui empêche de suivre le calcul ou un saut logique. Une variante seulement plus courte n'est pas une amélioration si elle réduit la compréhension. Comparer à la référence d'hyperplan et aux retours de l'utilisateur, mais ne pas reproduire mécaniquement sa structure dans un problème différent. Conserver un défaut local de typographie comme MINEUR si le sens et la lecture ne sont pas altérés.

## Gate C : schéma, compilation et contenu

- Vérifier JSON avec le schéma du runtime, IDs uniques, compteurs automatiques, plan visuel complet, correspondance des corrections et questions.
- Vérifier le reçu du publisher et les erreurs réelles ; vérifier avant/après l'extension de mode étude l'égalité de la séquence des formules, leur contenu et le texte, les figures, les ancres et le Sommaire unique.
- Contrôler par inspection du DOM et du texte rendu que tous les numéros de questions sont gras (énoncé ET correction), que la phrase rejetée est absente, que la correction n'est pas indexée comme un théorème, et que les polices et les composants canoniques sont conservés.
- Contrôler les licences, les données privées et les liens avant publication publique. Les contrôles du starter doivent être actualisés pour ne plus attendre des JSON vides lorsque le contenu est créé.

## Gate D : navigateur et usage

Exécuter le HTML final réel dans un navigateur disponible, avec zéro exception JS non résolue. Tester chaque bouton de correction (indépendance, état initial fermé, ouverture et fermeture, attributs ARIA, clavier Entrée/Espace), Tout afficher/Tout masquer, navigation, ancres et copie des formules si prise en charge. Tester le site par chemin relatif, hors ligne, à largeur desktop et mobile (par exemple 1100 px et 390 px). Ouvrir et inspecter des captures des sections critiques, formules longues, matrices, alignements et figures ; vérifier l'absence de débordement global, de glyphes manquants et d'images cassées. Tester les états ouverts, pas seulement l'accueil. Vérifier la lecture réelle des `aligned` : alignement des opérateurs et des commentaires, absence de parenthèses ajoutées, largeur du départ, taille lisible des caractères et position des transitions. Le défilement local est préférable à une réduction excessive de la taille. Une image seule ne prouve pas que les interactions fonctionnent.

## Rapport hors document

| Statut | Signification |
|---|---|
| CRITIQUE | Résultat faux, hypothèse essentielle perdue, énoncé changé, fuite de solution ou diffusion non autorisée |
| MAJEUR | Preuve incomplète, dépendance manquante, correction absente, échec de compilation ou fonctionnalité cassée |
| MINEUR | Problème local de typographie, espacement ou lisibilité sans effet sur le sens |

Consigner chaque défaut avec identifiant, emplacement, preuve et correction. Toute anomalie critique/majeure bloque la livraison comme version validée. Ne pas publier un candidat à la place du dernier HTML validé. Si des tests ne peuvent pas être exécutés, écrire « non vérifié » et la raison, pas « PASS ».

Format minimal du rapport : version/source, périmètre exact, couverture exercices/questions, contrôles A/B/C/D avec résultats et preuves, éléments non vérifiés, modifications éditoriales, état final (validé / partiel / bloqué). Ne pas inclure ce rapport dans la page destinée à l'étudiant. Distinguer test structurel, audit mathématique, test de navigateur, et approbation utilisateur. Aucun ne remplace les autres.
