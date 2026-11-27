---
name: baco-td-workflow
description: Use when correcting, preparing, revising or publishing BACO TD1 to TD5, selecting course reminders, giving hints or checking a BACO exercise.
---

# Orchestration des TD BACO

Lire [le contrat de projet](../../references/project-contract.md) à chaque nouvelle tâche de TD. Ce routeur est le point d'entrée, non une obligation de charger toutes les anciennes skills à chaque question. Charger seulement les modules utiles à la tâche ; pour un TD complet, tous les modules ci-dessous sont requis.

## Routage

| Demande | Skills à lire après le contrat |
|---|---|
| Énoncé ou lecture d'un TD | `baco-source-fidelity` |
| Indice ou méthode sans solution | `baco-source-fidelity`, `baco-rigorous-corrections`, `baco-pedagogical-design` (mode indice) |
| Rappel, définition ou théorème | `baco-source-fidelity`, `baco-course-callouts`, `baco-pedagogical-design` |
| Correction d'une tentative | `baco-source-fidelity`, `baco-rigorous-corrections`, `baco-quality-gates` (audit local) |
| Correction intégrale d'un TD / page HTML | Tous les modules, dans l'ordre ci-dessous |
| Modification esthétique seulement | `baco-mathreact-publishing`, `baco-quality-gates` ; ne pas réécrire la mathématique |

Les modules se trouvent dans des dossiers voisins, chacun avec son `SKILL.md`.

## Pipeline complet

Pour toute rédaction ou révision mathématique, ouvrir [le standard éditorial v1.1](../../references/editorial-standard.md). Les deux passes construction et raffinement sont obligatoires, y compris en chat.

1. **Cadrer.** Déterminer le TD, les exercices, les sous-questions demandées, le fichier cible et la version des sources. Sans sélection, traiter tous les exercices du TD demandé. Préserver les pages hors périmètre.
2. **Inventorier.** Appliquer [source-fidelity](../baco-source-fidelity/SKILL.md). Construire la correspondance source → exercice → sous-question → résultat du cours, relever les dépendances et ambiguïtés.
3. **Structurer.** Appliquer [course-callouts](../baco-course-callouts/SKILL.md). Regrouper les exercices consécutifs selon les prérequis communs sans changer leur ordre ; placer les rappels juste avant leur première utilisation.
4. **Résoudre.** Appliquer [rigorous-corrections](../baco-rigorous-corrections/SKILL.md). Comparer les méthodes réellement plausibles, choisir la plus naturelle, sûre et efficace compatible avec le cours ; construire le raisonnement depuis le résultat du cours, dériver le premier geste et expliciter les sous-objectifs ; vérifier chaque preuve avant mise en forme.
5. **Éditer.** Appliquer [pedagogical-design](../baco-pedagogical-design/SKILL.md). Raffiner avec le standard : réduire les répétitions et blocs inutiles, garder les sous-objectifs, aligner les opérations homogènes et les justifications. Ajouter une intuition, une méthode ou un piège seulement s'ils améliorent la compréhension ou le transfert ; isoler les informations qui dévoilent la solution.
6. **Auditer la mathématique.** Appliquer les gates A et B de [quality-gates](../baco-quality-gates/SKILL.md). Corriger tout défaut critique ou majeur ; ne pas attendre le compilateur pour vérifier les preuves.
7. **Publier.** Appliquer [mathreact-publishing](../baco-mathreact-publishing/SKILL.md). Produire une source Markdown éditable, le JSON schemaVersion 2 et le plan visuel, puis compiler et intégrer au site. Conserver le dernier HTML validé en cas d'échec.
8. **Vérifier.** Passer les gates C et D, notamment l'inspection des chaînes et des commentaires à largeur réelle. Lire les rapports et inspecter le rendu. Livrer le document, ses sources et les éléments de validation séparés. Une demande de correction en chat ne déclenche pas de publication.

## Modèle du document visible

```text
TD n
Sommaire automatique
1. Thème mathématique
   Rappels du cours (Définition / Théorème / Méthode)
   Exercice k (énoncé et sous-questions)
     Correction [fermée]
   Exercice k+1
     Correction [fermée]
2. Thème mathématique suivant
   Nouveaux rappels nécessaires
   Exercices et corrections
```

Ni introduction administrative ni duplication systématique du cours complet. La référence de cours et la preuve d'exhaustivité restent dans le registre éditorial. Si le temps ou une source manque, marquer précisément les exercices incomplets au lieu de les supprimer ou les déclarer corrigés.

## Exemple de routage

« TD1, exercices 1 à 3 » : conserver les trois numéros, préparer les rappels de calcul différentiel puis des matrices symétriques, construire trois corrections repliables. Ce n'est pas une autorisation de corriger les exercices 4 et suivants, ni de publier les originaux privés.
