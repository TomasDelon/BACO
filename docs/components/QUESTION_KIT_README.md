# Questions repliables : modèle MathReact, TP1 v11

## But
Transférer uniquement l’interaction question/correction approuvée à un autre TD ou TP, quelle que soit la matière. L’exemple est autonome ; il ne remplace pas le moteur MathReact. Les trois questions d’algorithmique sont fictives et servent uniquement à tester la mise en page.

## Contrat visuel et fonctionnel
- Question et correction constituent un seul conteneur de même largeur. Les deux contenus ont exactement le même retrait horizontal (11 px, 9 px sur petit écran).
- Fermé au départ : bordure transparente, texte normal, « Question n. » en bleu gras. Marges compactes : 2 px au-dessus, 3 px en dessous. Aucun libellé Correction visible.
- Survol ou focus clavier : fond gris clair #f2f3f5, sans contour visible, et bouton chevron bleu à droite (30 × 30 px). Réserver la place du bouton, même invisible, pour éviter tout changement de mise en page au survol. Le bouton seul contrôle l’ouverture ; le texte reste sélectionnable.
- Ouvert : un seul contour fin #d5dbe2, rayon 9 px, partagé entre question et réponse ; fond gris de l’en-tête, fond blanc de la correction, une ligne interne #e0e3e8. Pas de retrait supplémentaire ni de seconde bordure. Marges extérieures 5 px et 6 px. Le chevron reste visible et tourne de 180°. « Correction » en bleu gras, non cliquable.
- Conserver tous les paragraphes, sous-questions, figures, tableaux et formules du sujet dans l’en-tête visible. L’intégralité de la correction se trouve dans la zone repliable.
- Chaque question s’ouvre indépendamment. Le bouton est accessible au clavier, possède aria-expanded, aria-controls et un libellé mis à jour. Sur écran tactile, le bouton reste visible (40 × 40 px). Respecter prefers-reduced-motion.
- À l’impression, ouvrir les corrections et restaurer l’état après impression ; masquer les boutons.

## Intégration dans un document existant
1. Lire les sources du TD cible, et conserver le HTML MathReact authentique et ses composants (titres, formules LaTeX, callouts, tableaux, code). Ne pas reconcevoir le cours.
2. Extraire ou identifier les limites sémantiques de chaque question et sa correction. Déplacer les nœuds existants, sans réécrire leur HTML interne. Chaque conteneur possède une seule question et une seule réponse. Préserver le contexte partagé hors des questions. Les IDs et aria-controls doivent rester uniques et cohérents ; si la numérotation recommence, utiliser un identifiant stable distinct par exercice.
3. Reprendre la structure HTML des trois exemples de demo.html : `.rs1-question-interaction-demo` contient `.rs1-question-row` et `details.rs1-correction`. L’en-tête contient `.rs1-question-body` (tous les blocs de l’énoncé) et le bouton `.rs1-question-toggle`. Le details contient un summary masqué, non tabulable, et `.rs1-solution`. Ne jamais placer un bouton dans un autre bouton.
4. Dans le conteneur de lecture existant, ajouter la classe `.rs1-interactive` si nécessaire. Intégrer question.css et question.js dans le HTML final. Le CSS et le runtime d’interaction ont été extraits du véritable TP1 v11 ; la démo ajoute uniquement une petite feuille de style de lecture pour fonctionner sans moteur externe. Ne pas substituer cette feuille de style de démonstration à la typographie MathReact du document cible. Si un gestionnaire d’impression existe déjà, ne pas installer deux fois cette fonctionnalité ; réutiliser celui en place.
5. Adapter le libellé accessible au numéro affiché (le runtime fourni prend la valeur après `question-` dans `data-question-interaction`). Si les IDs du document cible sont différents, dissocier le numéro affiché de l’identifiant stable. En cas de rendu React dynamique, initialiser les contrôles après montage ; ne pas réécrire des nœuds encore gérés par React de façon conflictuelle.
6. Vérifier que tous les énoncés et corrections correspondent à l’original. Tester ouverture/fermeture de chaque bouton, plusieurs corrections ouvertes, hover sans changement de géométrie, clavier, mobile, impression/restauration, largeur des contenus et absence d’erreurs de console. Ouvrir le HTML final dans un navigateur hors ligne ; un simple extrait de code n’est pas une validation.

## Fichiers
- demo.html : exemple autonome interactif, avec code CSS et JS intégré ; lisible directement dans un navigateur et transmissible à un autre chat.
- question.css : règles exactes du TP1 v11, à intégrer au profil existant.
- question.js : runtime de disclosure et gestion d’impression d’origine.
- validation.json : résultats de la vérification sur cette démo, pas une validation de l’intégration dans un futur document.

Référence de provenance : RS1_TP1_MathReact_v11.html, SHA-256 `dab085baa08c061cd75a13014e102443fbc66dbcbd90b24ba4dc572e0e119a2e`.
