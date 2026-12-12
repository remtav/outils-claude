---
description: Affiche l'état d'une vague en un tableau (issue, PR, état, sujet), lu sur GitHub seulement ; n'écrit rien et ne lance aucun sous-agent. Argument facultatif - un numéro de vague (3 ou vague-3) ; sans argument, la dernière vague non fermée du journal.
argument-hint: [N | vague-N]
---

Tu produis la **mise à jour** de la vague demandée : `$ARGUMENTS`. Lecture seule : **aucune écriture** (ni journal, ni GitHub, ni fichier), **aucun sous-agent**, aucune question.

Accès GitHub : outils MCP GitHub (`mcp__github__*`) ; `gh` en alternative. Le dépôt se lit dans `git remote get-url origin`.

## 1. Quelle vague

- `N` ou `vague-N` → l'étiquette `vague-N`.
- Rien → la dernière vague non fermée du journal `.claude/journal-vagues.md` tel qu'il est sur `main` (`git fetch -q origin main && git show origin/main:.claude/journal-vagues.md`) ; définition à l'étape 0 de `/kalmia:vague`. Aucune : réponds `Aucune vague non fermée` et arrête-toi.
- Autre chose → `Usage : /kalmia:update [N | vague-N]`.

## 2. État

Liste les issues `vague-N` (ouvertes et fermées) et, pour chacune, sa PR liée (corps contenant `Closes|Fixes|Resolves #<issue>`, limite de mot). Déduis l'état de GitHub seulement :

- `fusionnée` (PR fusionnée ou issue fermée) ;
- `en brouillon` ;
- PR ouverte : `CI en attente`, `CI échouée`, `CI absente`, `révision en attente` ou `attend l'humain (<raison>)` ; ajoute `conflit` si la branche est en conflit ;
- sans PR : `non lancée`, `bloquée (<catégorie> : <raison>)` d'après la dernière ligne de l'issue au journal, ou `non préparée` sans l'étiquette `prête`.

## 3. Affichage

Un **tableau**, une ligne par issue, rien d'autre qu'un titre et la ligne de points :

```
Vague N — <points complétés>/<points prévus> points
| Issue | PR | État | Sujet |
|---|---|---|---|
| #12 | #34 | fusionnée | titre de l'issue |
```

Colonnes de base : issue, PR, état, sujet (titre de l'issue) ; adapte-les au besoin (taille, SHA de tête, action attendue pour les lignes `humain :`). Points : tailles lues dans les étiquettes `taille-1`, `taille-2`, `taille-4`. Termine, s'il y en a, par `À décider par un humain : #<pr> — <ce qui est attendu>, …`.
