## Règles communes

1. Lire `CLAUDE.md` (ou `AGENTS.md`) et l'issue avant chaque tâche ; ne jamais élargir la portée de l'issue. Ce qui dépasse devient une nouvelle issue.
2. Consigner toute décision technique (outil, dépendance, hébergeur, structure, ressource tierce) dans un ADR **avant** de l'implémenter, d'après le gabarit [`docs/adr/0000-gabarit.md`](docs/adr/0000-gabarit.md). S'écarter d'un ADR accepté exige un nouvel ADR approuvé par la personne responsable du projet.
3. Ne livrer que par PR, avec tests, CI verte et revue indépendante « Approuvé ».
4. Aucun secret dans le dépôt ; aucune donnée personnelle dans les journaux, captures ou fixtures.
5. Les tests restent hors ligne : aucun appel réseau, toute extraction est vérifiée sur des fixtures figées.

## Définition de terminé commune

S'ajoute aux critères d'acceptation de chaque issue. Les deux sont recopiés en cases à cocher dans la PR.

- [ ] Vérification rapide ([`.claude/verification-implementeur`](.claude/verification-implementeur)) et CI vertes
- [ ] Tests ajoutés ou mis à jour pour le comportement changé, et non triviaux
- [ ] Aucun secret ; analyse gitleaks verte
- [ ] Dépendances nouvelles justifiées et verrouillées
- [ ] ADR rédigé pour toute décision technique (ou « aucune décision »)
- [ ] Documentation à jour
- [ ] Critères de l'issue cochés
- [ ] Revue « Approuvé » sur le dernier commit

## Liste de contrôle de revue

Utilisée par le réviseur des vagues, la revue Claude en CI et toute personne qui relit :

- [ ] Conforme à l'issue et à sa portée ; aucun fichier hors sujet
- [ ] Tests pertinents et non triviaux ; CI verte
- [ ] Aucun secret ni donnée personnelle
- [ ] ADR présent pour toute décision technique ; ADR acceptés respectés ; sur un ADR accepté, seule une note datée, un lien, un statut ou une correction de forme est permise sans approbation
- [ ] Dépendances et ressources tierces justifiées, existantes (nom exact) et verrouillées
- [ ] Ce que le changement touche ailleurs (code partagé, autres pages, autres commandes) vérifié
- [ ] Documentation à jour

Verdict : **Approuvé** ou **Changements demandés**, pour un commit précis (SHA), chaque problème localisé (`fichier:ligne`) avec la correction attendue. Un nouveau commit demande une nouvelle revue.

## Conditions de fusion

Une PR est prête à fusionner quand toutes ces conditions sont vraies sur son **dernier commit** :

1. Elle n'est pas en brouillon et n'a aucun conflit avec sa branche de base.
2. Toutes les vérifications de CI sont terminées et au vert.
3. Une revue indépendante a rendu le verdict « Approuvé » sur ce commit ; l'auteur n'est pas son propre réviseur. Dans une vague, c'est le marqueur de `kalmia:reviseur`, vérifié par la garde de fusion.
4. Aucun « Changements demandés » en suspens et aucun fil de revue non résolu.
5. Les critères de l'issue et la définition de terminé commune sont cochés dans la PR.
6. La personne responsable du projet l'a approuvée explicitement si elle modifie un fichier listé dans [`.claude/approbation-humaine`](.claude/approbation-humaine) ou change la décision d'un ADR accepté.

Si une seule condition manque, personne ne fusionne : l'auteur écrit dans la PR ce qui manque.

## Si bloqué

Décrire le blocage dans l'issue, proposer deux options (avec leurs conséquences), poser l'étiquette `à-préciser` et s'arrêter. La personne responsable choisit en un commentaire ; le travail reprend ensuite.
