#!/usr/bin/env bash
# Le rythme d'un dépôt (votre harnais, vos règles d'agent) en commits : total sur la période, commits par mois,
# et des jalons optionnels. Lecture seule (`git rev-list`, `git log`, `git show`). Heures dans le fuseau de TZ.
#
# usage : commits-workflow.sh [dépôt] [début AAAA-MM-JJ] [fin AAAA-MM-JJ] [jalon…]
#         (défaut : dépôt courant, du 1er commit à aujourd'hui, sans jalon)
# E29 du talk : TZ=Europe/Paris commits-workflow.sh ~/workflow 2026-05-05 2026-12-13 \
#                 c65af93 eb309a1 d9a3443 1e46814 162cc03 4584eb0 3b61fb3
set -euo pipefail
WF=${1:-.}
SINCE=${2:-$(git -C "$WF" log --reverse --format=%ad --date=format-local:%Y-%m-%d | head -1)}
UNTIL=${3:-$(date +%Y-%m-%d)}
shift $(($# < 3 ? $# : 3))

echo "# Commits de $WF du $SINCE au $UNTIL (branche courante, $(git -C "$WF" rev-parse --abbrev-ref HEAD))"
git -C "$WF" rev-list --count --since="$SINCE 00:00" --until="$UNTIL 23:59" HEAD

echo; echo "# Commits par mois"
git -C "$WF" log --since="$SINCE 00:00" --until="$UNTIL 23:59" --format=%ad --date=format-local:%Y-%m HEAD | sort | uniq -c

if [ $# -gt 0 ]; then
  echo; echo "# Jalons"
  for h in "$@"; do
    git -C "$WF" show -s --format='%h %ad %s' --date=format-local:'%Y-%m-%d %H:%M' "$h"
  done
fi
