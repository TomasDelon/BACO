---
name: baco-pedagogical-design
description: Use when sequencing BACO course reminders and exercises, choosing an explanation, a worked example, a useful figure, a hint, a trap or a transferable insight without revealing hidden corrections.
---

# Pédagogie et efficacité de lecture

**Objectif :** permettre de comprendre, résoudre puis reconnaître seul une structure mathématique. Réduire la charge inutile sans réduire l'exigence mathématique. Ce module adapte les références de pédagogie et de tutorat à un document de correction, pas à une séance de tutorat obligatoire.

## Fondement et règle prioritaire

Lire [le standard éditorial](../../references/editorial-standard.md) et [les fondements pédagogiques](../../references/pedagogical-foundations.md). *The Math Academy Way*, p. 219, décrit le regroupement des étapes d'un exemple résolu en sous-objectifs (micro-scaffolding / subgoal labeling). En BACO, une phrase courte annonce le but et l'outil de la chaîne suivante ; elle ne devient pas une rubrique obligatoire. Les p. 74–75 motivent l'ancrage dans les prérequis, les p. 222–223 le retrait graduel des aides et les p. 225, 227 la cohérence des patrons de base. Cette adaptation ne permet pas d'inférer la maîtrise du lecteur.

## Progression d'un TD

1. Repérer les prérequis réellement nécessaires à chaque groupe d'exercices consécutifs. Introduire ceux qui manquent ; ne pas réexpliquer tout le cours.
2. Donner le cadre et les énoncés formels avec `baco-course-callouts`. Si une notion est difficile, ajouter une intuition courte ou un exemple minimal différent de l'exercice demandé.
3. Laisser l'étudiant travailler sur l'énoncé. Les corrections fermées permettent une tentative indépendante. Les rappels visibles ne contiennent ni calcul spécifique, ni réponse, ni indice qui résout précisément la question à venir.
4. À l'ouverture, faire comprendre le signal, le premier geste dérivé du cours, le sous-objectif et les transformations nécessaires. La densité est un moyen de réduire la charge cognitive, pas une fin : préserver la phrase qui explique pourquoi l'on effectue le calcul. La première occurrence d'une technique difficile peut être plus détaillée ; les suivantes réutilisent les rappels établis sans omettre les justifications propres au nouvel exercice.
5. Si une leçon est réellement transférable, l'exprimer en une à deux phrases à la fin de la correction : signal → geste utile, ou piège → raison → bon réflexe. Ne pas inventer une morale pour un calcul de routine.

## Adapter le niveau de détail

| Obstacle | Intervention |
|---|---|
| Symbole ou objet inconnu | Définition exacte avant emploi |
| Confusion de conditions | Comparaison formelle alignée, cas frontière ou contre-exemple |
| Blocage de méthode | Nommer le signal et le premier geste, puis justifier la méthode |
| Calcul complexe | Sous-objectif annoncé, étapes alignées homogènes et justifications locales sans parenthèses |
| Preuve abstraite | Départ logique explicite, décomposition si nécessaire, intuition distincte de la preuve |
| Technique déjà travaillée | Référence au rappel, pas de répétition inutile ; conserver la preuve complète |

Ne pas forcer un bloc « Analyse », « Énoncé compact », « Vérification », « Morale » ou un quiz après chaque exercice. Le processus de préparation les considère, mais le document n'affiche que le résultat utile. Ne pas présenter plusieurs variantes si une seule solution naturelle suffit. Le format de la page doit rester celui approuvé pour TD1.

## Illustrations

Pour chaque callout conceptuel, déterminer si une figure éclaire un invariant, une condition, une distinction ou un mécanisme. Consigner une décision `static`, `interactive` ou `text-only`, avec raison précise, dans le plan visuel du document. Favoriser les dessins géométriques exacts en convexité : segments, ensembles, épigraphes, frontières, hyperplans, niveaux de fonction, directions et courbure, seulement si les hypothèses et la nature de l'objet le permettent. Une coupe 2D doit être identifiée comme illustration d'un exemple, pas comme preuve du cas général.

- Choisir un SVG exact, TikZ ou un rendu scientifique déterministe. Vérifier les signes, labels, bornes, échelles, points inclus/exclus et géométrie à la main. Réutiliser le moteur MathReact réel pour les figures interactives prises en charge.
- Une figure statique suffit si l'interactivité n'enseigne rien de plus. Ne pas ajouter de curseurs, barres de lecture ou cadres décoratifs. Ne pas employer une image générative pour un diagramme dont l'exactitude fait partie de la preuve.
- Pour les transformations algébriques déjà entièrement exprimées par une formule, une décision text-only motivée est souvent appropriée. Une figure n'est jamais la preuve d'un résultat universel.
- Le placement respecte l'anti-spoiler : figures qui donnent la réponse dans la correction, figures générales à proximité du rappel correspondant. Une figure nécessaire à l'énoncé doit rester visible, sous réserve des droits de diffusion.

## Hors périmètre V1

Les idées de révision espacée, exercices supplémentaires, banques de méthodes/erreurs, flashcards et mesure de maîtrise restent utilisables pour une demande ultérieure distincte. Ne pas créer ces fonctionnalités ni modifier le nombre de pages V1 automatiquement. Extraire au plus les leçons utiles aux corrections en cours, sans attribuer au lecteur une maîtrise non évaluée.
