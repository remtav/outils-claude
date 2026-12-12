#!/usr/bin/env bash
# Vérifie les conventions du projet (copie du modèle plugins/kalmia/modeles/verifier-conventions.sh).
#   branche [nom]          nom de branche : <numéro-issue>-<slug> (défaut : branche courante)
#   commits <base> <tête>  sujets des commits de base..tête : Conventional Commits
#   message <fichier>      première ligne d'un message de commit (hook commit-msg)
# Utilisé par pre-commit (.pre-commit-config.yaml) et par la CI (.github/workflows/conventions.yml).
set -euo pipefail

BRANCHE='^(main|[0-9]+-[a-z0-9]+(-[a-z0-9]+)*|dependabot/.+|claude/.+)$'
SUJET='^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert|journal)(\([a-z0-9._/-]+\))?!?: .+'
TOLERES='^(Merge |Revert "|fixup! |squash! |amend! )'

verifier_sujet() {
  if [[ "$1" =~ $TOLERES || "$1" =~ $SUJET ]]; then
    return 0
  fi
  echo "Message non conforme (Conventional Commits, ex. « fix: keep focus visible ») : « $1 »" >&2
  return 1
}

case "${1:-}" in
  branche)
    nom="${2:-$(git rev-parse --abbrev-ref HEAD)}"
    if [[ ! "$nom" =~ $BRANCHE ]]; then
      echo "Branche « $nom » non conforme : attendu <numéro-issue>-<slug>, ex. 42-page-404." >&2
      exit 1
    fi
    echo "Branche « $nom » conforme."
    ;;
  commits)
    rc=0
    while IFS= read -r sujet; do
      verifier_sujet "$sujet" || rc=1
    done < <(git log --no-merges --format=%s "${2:?base requise}..${3:?tête requise}")
    [[ $rc -eq 0 ]] && echo "Messages de commit conformes."
    exit $rc
    ;;
  message)
    verifier_sujet "$(head -n 1 "${2:?fichier requis}")"
    ;;
  *)
    echo "Usage : $0 branche [nom] | commits <base> <tête> | message <fichier>" >&2
    exit 2
    ;;
esac
