---
description: Prépare le projet courant pour la mécanique des vagues (plugin kalmia) - modèle d'issue, journal, règles communes et de planification dans CLAUDE.md, commandes de vérification, CI de conventions, CI de base, Dependabot, revue Claude en CI, gabarits de PR et d'ADR, réglages Claude Code (marketplace, plugin, mise à jour au démarrage), étiquettes taille-*, prête et à-préciser. Idempotent - n'écrase jamais un fichier existant. Argument facultatif - la commande de vérification rapide.
argument-hint: "[commande de vérification]"
---

Tu prépares le **projet courant** (racine du dépôt git, `git rev-parse --show-toplevel`) pour les vagues. Argument : `$ARGUMENTS`.

Les modèles sont dans le plugin, en lecture seule : `${CLAUDE_PLUGIN_ROOT}/modeles/`. Tu écris **seulement dans le projet**, jamais dans le plugin. Tu n'écrases et ne réécris **aucun fichier existant** : pour chaque fichier déjà présent, tu le laisses tel quel et tu le notes « déjà en place ». Seule exception, l'ajout de sections à la fin de `CLAUDE.md` ou d'`AGENTS.md` (étape 3), et seulement si elle n'y est pas déjà.

Ne crée ni branche, ni commit, ni PR : l'utilisateur relit et commite lui-même.

## 0. Le dépôt prime

**Ce que le dépôt fait déjà prime sur ce que ce plugin installe** : ne crée jamais un fichier, une section ou un workflow qui double un équivalent existant, même sous un autre nom (ex. `.github/issue_template.md` vaut pour `tache.md`, un workflow qui fait déjà la revue IA vaut pour `claude-review.yml`). Note-le « remplacé par <fichier> ».

**Dépôt issu du modèle `remtav/repo-template`** (`AGENTS.md`, `scripts/verifier.sh` et `scripts/demarrer.sh` présents) : ses règles, sa CI (conventions, secrets, revue IA), ses gabarits et Dependabot suffisent. Les étapes 2 à 4 se réduisent à :

- créer, s'ils manquent : `.claude/settings.json`, `.claude/journal-vagues.md` et `.claude/verification-implementeur` (`bash scripts/verifier.sh`) ;
- ajouter à la fin d'`AGENTS.md` le modèle `regles-depot-prioritaire.md`, s'il n'a pas de section `## Vagues (plugin kalmia)` ;
- créer les étiquettes `taille-1`, `taille-2`, `taille-4`, `approbation-humaine`, `prête` et `à-préciser` seulement (commandes à l'étape 4).

Rien d'autre : ni `tache.md`, ni `tests-complets` (la release reprend alors la vérification rapide), ni les fichiers `.claude/approbation-humaine` et `.claude/binaires-autorises` (à créer à la main au premier besoin ; l'étiquette `approbation-humaine`, elle, est créée), ni règles communes ou de planification. Si `scripts/verifier.sh` affiche encore « aucune vérification configurée », signale-le sous `À vérifier :` (la release refusera de poser un tag). Passe ensuite au résumé. Les étapes qui suivent valent pour les autres dépôts.

## 1. Commandes de vérification

Détermine deux commandes, dans cet ordre de priorité :

- **Vérification rapide** (lancée avant qu'un implémenteur termine ; lint + tests unitaires, pas de tests lents) :
  1. l'argument, s'il est donné ;
  2. sinon la première ligne utile d'un `.claude/verification-implementeur` existant ;
  3. sinon déduite du projet : `package.json` (scripts `lint`, `test:unit`, `test:node`, `test`, ex. `npm run lint && npm test`), `pyproject.toml` / `setup.cfg` / `pytest.ini` (`python3 -m pytest -q`), `Makefile` (cible `test` ou `check`), `Cargo.toml` (`cargo test`), `go.mod` (`go test ./...`) ;
  4. sinon, demande-la à l'utilisateur (une question, avec ta meilleure proposition). S'il n'y en a vraiment aucune, utilise `true` et signale-le dans le résumé.
- **Suite complète** (lancée par `/kalmia:release` avant un tag) : la première ligne utile d'un `.claude/tests-complets` existant, sinon la suite complète déduite du projet (ex. `npm ci && npm test`), sinon la vérification rapide.

## 2. Fichiers à créer s'ils manquent

| Fichier du projet | Modèle | Remplacement |
|---|---|---|
| `.claude/settings.json` | `settings.json` | — (si le fichier existe : ne pas le modifier ; comparer ses clés à celles du modèle, voir le résumé) |
| `.github/ISSUE_TEMPLATE/tache.md` | `tache.md` | — |
| `.claude/journal-vagues.md` | `journal-vagues.md` (réglages, format, aucune vague) | — |
| `.claude/verification-implementeur` | `verification-implementeur` | `{{VERIFICATION}}` → vérification rapide |
| `.claude/tests-complets` | `tests-complets` | `{{TESTS_COMPLETS}}` → suite complète |
| `.claude/approbation-humaine` | `approbation-humaine` | — (liste vide : à remplir par le projet) |
| `.claude/binaires-autorises` | `binaires-autorises` | — |
| `.github/pull_request_template.md` | `pull_request_template.md` | — |
| `docs/adr/0000-gabarit.md` | `adr-gabarit.md` | — |
| `scripts/verifier-conventions.sh` | `verifier-conventions.sh` | — (rendre exécutable : `chmod +x`) |
| `.pre-commit-config.yaml` | `pre-commit-config.yaml` | — |
| `.github/workflows/conventions.yml` | `conventions.yml` | — |
| `.github/workflows/ci.yml` | `ci.yml` | `{{PREPARATION}}` → étapes de préparation (voir ci-dessous) |
| `.github/dependabot.yml` | `dependabot.yml` | `{{ECOSYSTEMES}}` → blocs des écosystèmes (voir ci-dessous) |
| `.github/workflows/claude-review.yml` | `claude-review.yml` | — |

Pour chacun : s'il existe, « déjà en place » ; sinon, lis le modèle (`${CLAUDE_PLUGIN_ROOT}/modeles/<modèle>`), fais le remplacement, et écris le fichier (crée les dossiers au besoin).

Si `.claude/settings.json` existe, lis ses clés `extraKnownMarketplaces.outils-claude`, `enabledPlugins["kalmia@outils-claude"]` et `hooks.SessionStart` (une commande qui contient `plugin update kalmia@outils-claude`). Chacune qui manque est notée « à fusionner » : la personne la recopie depuis le modèle, ou laisse Claude le faire si elle le demande.

Workflows déjà présents : si un workflow de `.github/workflows/` lance déjà gitleaks ou vérifie les messages de commit, ne crée pas `conventions.yml` ; si un workflow déclenché par `pull_request` lance déjà la vérification ou les tests du projet, ne crée pas `ci.yml`. Note-les « remplacé par <fichier> » dans le résumé. Ces workflows sont installés par défaut : la personne supprime avant de commiter ceux qu'elle ne veut pas.

### Préparation de la CI et écosystèmes

`ci.yml` lit sa commande dans `.claude/verification-implementeur` (une seule source). Il ne reste qu'à préparer l'outillage, déduit du projet comme la vérification rapide. Règles dans cet ordre, cumulables ; chaque étape est indentée de 6 espaces, comme `- uses: actions/checkout@v7` du modèle :

- `package.json` : si `pnpm-lock.yaml`, `pnpm/action-setup@v6` (`with: package_json_file: package.json`) ; puis `actions/setup-node@v7` avec `node-version-file: .nvmrc` si `.nvmrc` existe, sinon `node-version: lts/*`, et `cache: pnpm|npm|yarn` selon le fichier de verrou ; puis l'installation verrouillée : `pnpm install --frozen-lockfile`, `npm ci` (`package-lock.json`) ou `yarn install --frozen-lockfile` (`yarn.lock`). Écosystème Dependabot `npm`.
- `pyproject.toml`, `requirements.txt` ou `setup.cfg` : `actions/setup-python@v6` (`python-version-file: .python-version` s'il existe, sinon `python-version: "3.x"`), puis `pip install -r requirements.txt` si présent, sinon `pip install -e .` si `pyproject.toml` déclare un projet ; ajoute `pip install pytest` si la vérification rapide appelle pytest et qu'aucun fichier ne le déclare. Écosystème `pip`.
- `Cargo.toml` : rien à préparer (Rust est sur `ubuntu-latest`), écosystème `cargo`. `go.mod` : `actions/setup-go@v6` avec `go-version-file: go.mod`, écosystème `gomod`.
- Aucun : supprime la ligne `{{PREPARATION}}` ; aucun bloc à la place de `{{ECOSYSTEMES}}` (supprime la ligne).
- Chaque bloc Dependabot ajouté à la place de `{{ECOSYSTEMES}}` reprend les clés du bloc `github-actions` du modèle (`directory: /`, `interval: monthly`, `rebase-strategy: disabled`, `labels: [dependances]`), avec `commit-message: prefix: chore, include: scope`, un groupe `mineures` (`update-types: [minor, patch]`), et `timezone:` seulement si le `CLAUDE.md`/`AGENTS.md` du projet cite un fuseau.
- Si une version d'action citée n'existe plus, prends la dernière majeure (`git ls-remote --tags https://github.com/<action>`) et dis-le dans le résumé.

## 3. `CLAUDE.md` (ou `AGENTS.md`)

Fichier cible : `AGENTS.md` s'il existe **et** que `CLAUDE.md` contient `@AGENTS.md` ; sinon `CLAUDE.md`. Deux contenus à ajouter, dans cet ordre : `${CLAUDE_PLUGIN_ROOT}/modeles/regles-communes.md` (règles communes, définition de terminé commune, liste de contrôle de revue, conditions de fusion, si bloqué), puis `${CLAUDE_PLUGIN_ROOT}/modeles/regles-planification.md` (remplacements `{{VERIFICATION}}` et `{{TESTS_COMPLETS}}` faits).

- Fichier cible absent : crée `CLAUDE.md` avec un titre `# CLAUDE.md`, une ligne vide, puis les deux contenus.
- regles-communes.md : ajouté à la fin, précédé d'une ligne vide, si le fichier cible n'a pas déjà de section `## Définition de terminé commune` ; sinon « déjà en place ».
- regles-planification.md : ajouté à la fin, précédé d'une ligne vide, si le fichier cible n'a ni section `## Règles de planification` ni `## Planification` ; sinon « déjà en place ». Si la section existante ne mentionne pas les commandes de vérification, signale-le dans le résumé.
- Rien n'est jamais modifié dans une section existante ; le reste du fichier n'est pas touché. L'installateur ne crée pas d'`AGENTS.md`.

## 4. Étiquettes

Crée les étiquettes `taille-1`, `taille-2`, `taille-4`, `approbation-humaine` (issue dont la PR exige l'approbation d'une personne, voir `.claude/approbation-humaine`), `prête` (issue préparée par `/kalmia:issue`, lancée par `/kalmia:vague`), `à-préciser` (issue qui attend une décision), `dependances` (PR de Dependabot) et `revue-claude` (relance la revue Claude) si elles n'existent pas (dépôt `owner/repo` d'après `git remote get-url origin`) : outils MCP GitHub s'il y en a un pour les étiquettes, sinon `gh label create taille-1 --description "1 point" --force` (de même pour 2 et 4 ; `approbation-humaine` : `--description "La PR exigera l'approbation d'une personne"`, `prête` : `--description "Issue préparée, prête pour une vague"`, `à-préciser` : `--description "Décision manquante, voir Questions ouvertes"`, `dependances` : `--description "Mise à jour de dépendances (Dependabot)"`, `revue-claude` : `--description "Relancer la revue Claude sur le dernier commit"`) si `gh` est disponible et authentifié. Si aucun accès ne le permet, ne bloque pas : liste-les « à créer » dans le résumé. Dis aussi que les issues déjà ouvertes n'ont pas `prête` : elles passent par `/kalmia:issue #N` avant `/kalmia:vague`. Les étiquettes `vague-N` sont créées plus tard par `/kalmia:plan`.

## 5. Résumé (court)

```
Vagues installées dans <owner/repo ou dossier>
Créés : <fichiers>
Déjà en place : <fichiers>
Réglages : .claude/settings.json créé|déjà en place (à fusionner : <clés>)
CLAUDE.md : section ajoutée|créé|déjà en place
Règles communes : section ajoutée|déjà en place (<fichier>)
Gabarits : pull_request_template.md, docs/adr/0000-gabarit.md créés|déjà en place
Vérification : <commande rapide> ; suite complète : <commande>
CI : conventions.yml créé|déjà en place|remplacé par <fichier>
CI de base : ci.yml créé (préparation : <node|python|go|aucune>)|déjà en place|remplacé par <fichier> ; Dependabot : <écosystèmes>|déjà en place
Revue Claude : claude-review.yml créé|déjà en place
Local : lancer « pre-commit install » (hooks commit-msg et pre-push)
À faire : secret CLAUDE_CODE_OAUTH_TOKEN (claude setup-token, puis gh secret set CLAUDE_CODE_OAUTH_TOKEN) et application GitHub Claude sur le dépôt ; sans eux, la revue est sautée.
À relire : adapter la Définition de terminé commune et la Liste de contrôle de revue au projet (lint, build, site web…).
Étiquettes : créées|déjà là|à créer : taille-1, taille-2, taille-4, approbation-humaine, prête, à-préciser, dependances, revue-claude
Prochaine étape : relire et commiter ces fichiers, puis /kalmia:issue #N (issues existantes), /kalmia:plan, puis /kalmia:vague 1
```

Ajoute une ligne `À vérifier :` si une commande a été devinée ou vaut `true`.
