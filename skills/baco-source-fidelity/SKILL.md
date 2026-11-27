---
name: baco-source-fidelity
description: Use when locating or transcribing BACO exercises, checking course statements, resolving source differences, preparing a correction inventory or reviewing publication rights.
---

# Fidélité aux énoncés et au cours

Lire [le contrat](../../references/project-contract.md). L'énoncé fixe exactement le problème ; le cours fixe les notations et les résultats autorisés. Ne jamais substituer un exercice proche ou une ancienne année au document demandé.

## Préparation obligatoire

- Ouvrir la version réelle de `TD/TDn.pdf` et les passages utiles de `Cours/lectures_temp.pdf`, ou leurs versions explicitement désignées. Pour un PDF local, extraire le texte et inspecter visuellement les pages pertinentes : indices, exposants, matrices, signes, bornes, figures, mise en page des sous-questions. Ne pas employer un résumé comme substitut au PDF.
- Noter page PDF et, si différente, page imprimée. Inventorier tous les exercices et sous-questions avant de résoudre. Vérifier la sélection de l'utilisateur et les dépendances « en déduire », « on admet », « même question », « dans le cas où ».
- Si un corrigé est fourni, identifier sa provenance, puis vérifier sa solution indépendamment. Ne pas supposer qu'une correction antérieure générée est officielle ou correcte.
- Pour les résultats du cours, relever l'énoncé, le domaine, les hypothèses, la conclusion, la notation et le passage exact. Vérifier qu'il est disponible au niveau du TD, et non déduit d'une question future.

Pour chaque premier geste, distinguer le résultat exact du cours, sa spécialisation et un corollaire que l'on doit établir. Enregistrer la source du résultat réellement invoqué ; si une condition spécialisée n'est pas disponible, la dériver du cours avant de l'utiliser. L'exemple de projection sur un hyperplan dans [les fondements pédagogiques](../../references/pedagogical-foundations.md) illustre cette différence.

## Transcription et reformulation

En version privée autorisée, reproduire fidèlement l'énoncé, en conservant ordre, numéros, quantificateurs, paramètres, dimensions, conditions, indications et figures nécessaires. Les seuls changements silencieux permis sont typographiques (LaTeX valide, espaces, numéros de questions en gras). Une éventuelle faute mathématique ou lecture incertaine doit être consignée, jamais réparée par intuition. Le compactage concerne les rappels ou le cadre réintroduit dans le corrigé ; il ne transforme pas l'énoncé original en un autre problème. Ne pas ajouter de réponse, méthode ou hypothèse à la transcription.

Pour une version publique, appliquer le contrôle des droits du contrat. Si la reproduction n'est pas autorisée, produire un énoncé reformulé, clairement distingué de l'original, et conserver la transcription de contrôle en privé. Ne pas effacer les dépendances en reformulant.

## Registre de travail (hors page pédagogique)

Une ligne par question et une ligne par résultat de cours utilisé. Conserver au minimum les champs :

| Champ | Contenu |
|---|---|
| `id` | `td2-ex04-q2`, stable et unique |
| `source` | fichier/version, page PDF, repère imprimé |
| `statement_status` | exact-privé, reformulé-public, incertain |
| `givens` / `target` | objets/hypothèses ; résultat demandé |
| `depends_on` | questions et notions nécessaires |
| `course_refs` | passages précis, hypothèses d'application |
| `provenance` | SOURCE, DERIVED, EXTERNAL, OPEN QUESTION |
| `status` | à traiter, rédigé, vérifié, bloqué |
| `rights` | autorisé, non établi, non diffusé |

Le registre n'est pas du contenu visible et ne doit pas entrer en conflit avec le schéma MathReact : le stocker dans un fichier séparé, idéalement privé. Les ajouts pédagogiques sont DERIVED ; les résultats externes sont EXTERNAL, clairement séparés ; une ambiguïté non résolue est OPEN QUESTION.

## Conditions d'arrêt local

Un indice illisible, une hypothèse manquante, une contradiction matérielle ou un énoncé absent bloque la question concernée. Vérifier l'image originale et les sources pertinentes ; si le doute subsiste, le signaler précisément et traiter le reste sans inventer. Ne jamais qualifier « exact » un énoncé qui n'a pas été comparé à la source. Ne jamais qualifier « officiel » une solution générée.
