# TD 3 : revue mathématique indépendante

## Conclusion

Les 17 exercices ont été relus indépendamment, avec inspection visuelle des trois pages originales. **Conclusion : PASS.** Les deux retouches transmises au coordinateur ont été intégrées et vérifiées sur la version finale : portée complète de l’énoncé en 15(3), puis référence interne correcte en 15(7). Les autres hypothèses manquantes ou formulations erronées de la feuille sont déjà signalées et résolues explicitement dans les corrections.

Cette revue porte sur les mathématiques et la fidélité de transcription. Elle ne constitue pas un test du navigateur ou du compilateur. Le contenu TD 3 et son générateur n’ont pas été modifiés par le relecteur.

## Retouches intégrées et vérifiées

1. **15(3), portée de la preuve.** La première version imposait que C soit ouvert alors que l’énoncé autorise tout convexe. La version finale reprend exactement les huit blocs proposés. Le critère du premier ordre reste valable sur un convexe fermé ou de dimension inférieure, en définissant C¹(C) par une extension C¹ à un voisinage ouvert. Le fichier `td3-ex15-3-replacement.json` contient huit blocs prêts à intégrer : nécessité par quotient sur un segment, réciproque par combinaison des deux inégalités tangentes au point intermédiaire, puis substitution g = f − μ||·||²/2. La même convention est explicitement donnée pour 15(4), dont la preuve par intégration sur le segment est alors correcte sans rétrécir C.
2. **15(7), référence.** La version finale remplace « D’après la question précédente » par une référence expresse au critère hessien de **(5)**. La question (6) concerne la somme de fonctions convexes.

## Rectifications de la source déjà validées

- **15(5).** Sur un convexe de dimension inférieure, la convexité ne contrôle pas les directions normales au domaine. Le contre-exemple f(x₁,x₂)=μx₁²/2−x₂² sur R×{0} est exact. La preuve du critère hessien dans le cadre ouvert du cours est correcte.
- **15(8).** Pour un μ fixé, le critère exact est 2A ⪰ μI. A ≻ 0 équivaut à l’existence d’un module positif, et le module maximal vaut 2λmin(A). La correction distingue bien ces quantificateurs.
- **16.** La différentiabilité manque dans la feuille. Le contre-exemple |x| et l’hypothèse ajoutée explicitement sont pertinents. La rotation F(x₁,x₂)=(−x₂,x₁) est monotone mais n’est le gradient d’aucune fonction.

## Contrôle des exercices

| Exercice | Résultat de la relecture |
|---|---|
| 1 | Affine, norme et maximum : inégalités correctes pour tous les poids dans [0,1]. |
| 2 | Épigraphe : les deux sens sont prouvés, y compris les hauteurs arbitraires au-dessus du graphe. |
| 3 | Prolongement de segment dans tout R^n ; la borne uniforme donne f(x) ≤ f(y), puis symétrie. |
| 4 | Sous-niveaux convexes et inégalité avec le maximum : équivalence complète, sous-niveau vide inclus. |
| 5 | Corde et deux inégalités de pentes ; coefficients et signes des dénominateurs contrôlés. |
| 6 | Développement du déterminant : signe positif équivalent à la position sous la corde. |
| 7 | La réciproque continue est valide : niveau positif entre les deux derniers/premiers croisements, puis contradiction intégrale sur ce sous-segment. |
| 8 | Extrapolation : substitutions et domaines corrects, cas de poids nul séparé. |
| 9 | Composition : croissance de g puis convexité de g ; domaine intervalle vérifié. |
| 10 | Moyenne arithmétique-géométrique : poids nuls exclus et facteurs nuls de poids positif traités avant le logarithme. |
| 11 | Young : AM-GM pondérée avec poids 1/p et 1/q et valeurs a^p, b^q. |
| 12 | Quatre calculs corrects : bord 0 pour x^p, x log x, exponentielle, Hessienne de x²/y. |
| 13 | Pentes puis limites de la dérivée ; croissance de f′ et positivité de f″ lorsqu’elle existe. |
| 14 | Version simplifiée effectivement lue : F(x)=int_0^1 f(ux)du ; intégration de l’inégalité de convexité. |
| 15 | Huit parties examinées. La réparation de portée en (3) est intégrée mot pour mot et s’applique aussi à (4). Les rectifications explicites de (5) et (8) sont exactes. La référence de (7) pointe désormais vers le critère hessien de (5). |
| 16 | Omission de différentiabilité signalée ; monotonie du gradient prouvée ; rotation antisymétrique monotone sans potentiel en dimension 2. |
| 17 | Version simplifiée effectivement lue : somme de perspectives scalaires s²/t composées avec des applications affines ; domaine positif vérifié. |

## Preuves simplifiées effectivement examinées

**Exercice 14.** Le changement de variable F(x)=∫₀¹f(ux)du est valide pour x>0. Appliquer la convexité de f à u(λx+(1−λ)y), puis intégrer, donne immédiatement la convexité de F. Cette preuve couvre les hypothèses de la feuille et évite une dérivation inutile.

**Exercice 17.** Chaque terme ((Ax+b)ᵢ)²/(cᵀx+d) est la perspective convexe s²/t de l’exercice 12(4), composée avec une application affine. Le domaine C impose t>0 et est convexe. La somme de ces termes est donc convexe. La courte vérification de l’inégalité de convexité est suffisante.

Les anciennes descriptions de ces deux preuves dans le rapport de l’auteur précèdent ces simplifications ; la présente revue évalue la version actuelle.

## Trace

- Empreinte SHA-256 du contenu relu : `a7e04a5f92fffd6855d4d4ad2a65bedaf4cbde377029514831729fd38da1f201`.
- Empreinte SHA-256 du remplacement 15(3) : `2e36bf843ddb8244e26e463aafae7bd85ab8e5523161ff0cb118ed4e34dd17f3`.
- Les 17 sous-questions numérotées des exercices 1, 5, 12 et 15 sont présentes. Les autres exercices ont également été relus dans leur totalité.
- Aucun document source n’a été publié et aucune solution n’a été exposée hors de sa correction repliable par cette intervention.
- Les deux retouches ont été relues après leur intégration. La réserve mathématique initiale est levée. Aucun `\tag` incompatible ne subsiste dans le contenu JSON.
