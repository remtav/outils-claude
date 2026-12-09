<!--
Modèle de l'issue de séquence, créée par /kalmia:planifier après la validation du plan (étape 7)
et suivie par /kalmia:vague N sans autre consigne. Une seule issue pour toutes les vagues formées
par une planification ; étiquette `séquence`, jamais `vague-*` ni `taille-*`.

Le format est lu par /kalmia:vague : garde les titres `## Vague N (P/B)` et les sous-titres en gras
tels quels, une issue par ligne de liste, sous la forme `#n (taille)` ou `#n (taille, compte k)`.
Remplace les <…> ; supprime une sous-section vide (ex. pas de fin de vague) plutôt que de la laisser vide.
Les commentaires HTML comme celui-ci sont à retirer de l'issue.
-->
Séquence d'implémentation des **vagues <N> et <N+1>** (<P>/<B> et <P'>/<B> points), validée lors de `/kalmia:planifier` le <date>. Issue de suivi, pas une tâche : elle n'a ni étiquette `vague-*` ni `taille-*`. <Elle remplace #<précédente>.>

**`/kalmia:vague <N>` suit cette issue sans autre consigne.**

- **→** : dans une chaîne, une issue ne démarre qu'après la **fusion** de la précédente (ou sa fin, laissée ouverte ou bloquée).
- **‖** : les chaînes partent en parallèle.
- **Fin de vague** : les issues à approbation humaine passent en dernier.
- Les étiquettes `vague-N` restent la référence de l'appartenance à une vague. Cette issue fixe l'ordre, sans ajouter ni retirer d'issue.

## Vague <N> (<P>/<B>)

**Conditions de départ**
- <Aucune.> <ou : vague <N-1> fermée ; #a et #b fusionnées.>

**Chaîne A** (fichiers communs : `<chemin>`, `<chemin>`)
1. #<a> (<taille>) : <titre court>
2. #<b> (<taille>, compte <k>) : <titre court>

**En parallèle**
- #<c> (<taille>) : <titre court>

**Fin de vague**
- #<d> (<taille>) : <titre court> — à approbation (<fichier ou règle>)

**Approbations données d'avance**
- #<e> : `<fichier>`, voir « Décisions » de l'issue.

## Vague <N+1> (<P'>/<B>)

**Conditions de départ**
- Vague <N> fermée<, et #<x> fusionnée>.

**Chaîne A** (fichiers communs : `<chemin>`)
1. #<f> (<taille>) : <titre court>

## Hors vague

- #<g> : <en attente, reprise par #h, à fermer, …>
