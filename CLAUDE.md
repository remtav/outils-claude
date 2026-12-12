# CLAUDE.md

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

## Règles de planification

Mécanique des vagues fournie par le plugin `kalmia` (marketplace `outils-claude`). Le travail est découpé en **issues** (une unité implémentable seule, modèle [`tache.md`](.github/ISSUE_TEMPLATE/tache.md)), regroupées en **vagues** (étiquette `vague-N`, lancées par `/kalmia:vague N`), puis en **releases** (`/kalmia:release`).

- **Préparation** : une issue est **préparée** par `/kalmia:preparer-issue` (Opus : plan d'implémentation, tests, commandes de vérification, pièges) ou par `/kalmia:planifier` pour les issues qu'il place dans une vague, puis implémentée par `/kalmia:vague` (Sonnet). Étiquette `prête` = toutes les sections du modèle remplies, aucune question ouverte ; `à-préciser` = une décision manque (voir « Questions ouvertes »). `/kalmia:vague` ne lance pas l'implémenteur sur une issue sans `prête`.
- **Tailles** : petite = 1, moyenne = 2, grosse = 4 points, posées en étiquette `taille-1`, `taille-2` ou `taille-4`. Au-delà de 4, scinder l'issue.
- **Budget par vague** : 10 points au départ, ajusté par `/kalmia:planifier`. La valeur courante est notée à **un seul endroit** : la ligne `budget:` des réglages de [`.claude/journal-vagues.md`](.claude/journal-vagues.md). La somme des tailles d'une vague ne dépasse pas le budget (une issue seule plus grosse forme sa propre vague).
- **Estimations calibrées** : ligne `estimations:` des réglages du même journal (ajustements par type d'issue, tenus par `/kalmia:planifier`).
- **Priorité** : `/kalmia:planifier` classe les issues (priorité explicite, issues qui en débloquent d'autres, bugs avant fonctionnalités avant nettoyage, puis numéro) et remplit les vagues dans cet ordre, dans la limite du budget.
- **Fichiers** : des issues qui touchent les mêmes fichiers (section « Fichiers probablement touchés » du modèle) peuvent être dans la même vague ; `/kalmia:vague` les exécute **l'une après l'autre** (chaîne), les autres en parallèle.
- **Interaction humaine** : elle a lieu dans `/kalmia:planifier` (questions, décisions, validation du plan). Une fois les vagues formées, `/kalmia:vague` ne demande rien.
- **Dépendances** : une issue qui dépend d'une autre va dans une vague postérieure à la sienne, et seulement une fois la dépendance **fusionnée** (une PR ouverte ne suffit pas : `/kalmia:vague` ne lance pas l'issue dépendante).
- **Approbation humaine** : [`.claude/approbation-humaine`](.claude/approbation-humaine) liste les fichiers dont la modification exige l'approbation d'une personne avant fusion (source unique : la règle de fusion de ce fichier y renvoie). Les issues qui les touchent portent l'étiquette `approbation-humaine`, passent en fin de vague, et leur attente ne compte pas comme un échec. Les fichiers binaires qu'un implémenteur peut ajouter se déclarent dans [`.claude/binaires-autorises`](.claude/binaires-autorises) ; sinon le contrôle de fin les refuse.
- **Journal** : toute raison de blocage commence par une catégorie (`humain :`, `dépendance :`, `refusée :`, `CI :`, `coupure :`, `externe :`) ; une ligne identique à la dernière de la même issue n'est pas réécrite.
- **Fusion** : seulement si la CI a réussi **et** que le réviseur a approuvé le dernier commit (garde de fusion du plugin).

**Commandes de vérification** (lues par les hooks du plugin, dans ce projet) :
- rapide, avant qu'un implémenteur termine : `python3 -m unittest discover -s tests/hooks && python3 -m unittest discover -s tests/release && python3 -m unittest discover -s tests/plugin` — fichier [`.claude/verification-implementeur`](.claude/verification-implementeur) (la variable `VERIFICATION_IMPLEMENTEUR` la remplace) ;
- suite complète, avant un tag de release : `python3 -m unittest discover -s tests/hooks && python3 -m unittest discover -s tests/release && python3 -m unittest discover -s tests/plugin` — fichier [`.claude/tests-complets`](.claude/tests-complets) (la variable `RELEASE_TEST_CMD` la remplace).

Commandes : `/kalmia:preparer-issue <idée | #N> [brouillon]`, `/kalmia:planifier [K] [lecture-seule]` (pose les questions, prépare, forme les vagues), `/kalmia:vague <N | reprise>`, `/kalmia:release <tag> <N…>`. Le journal est commité directement sur `main` par la session qui lance `/kalmia:vague` ou `/kalmia:planifier`, sans PR.
