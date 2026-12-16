#!/usr/bin/env bash
# Rejoue une journée d'agents depuis GitHub, sans transcript : issues et PR ouvertes ce jour-là, merges, reviews,
# rafales de merges dans la même minute, et les commits du jour si un clone est donné.
# Lecture seule : `gh issue/pr list` et `git log`. Heures dans le fuseau de TZ (défaut : celui de la machine).
#
# usage : flotte.sh <propriétaire/dépôt> <AAAA-MM-JJ> [clone]
# exemple : TZ=Europe/Paris flotte.sh ValentinDumas/toolbox 2026-05-11 ~/Projects/perso/toolbox
# requiert : gh (authentifié), jq, git
set -euo pipefail
[ $# -ge 2 ] || { sed -n '6,8p' "$0" | sed 's/^# //' >&2; exit 2; }
REPO=$1 DAY=$2 CLONE=${3:-}
HM='(fromdate | strflocaltime("%H:%M:%S"))'
DAY_OF='(fromdate | strflocaltime("%Y-%m-%d"))'
# La recherche GitHub date en UTC : on part de la veille, puis on filtre sur le jour local.
PREV=$(jq -rn --arg d "$DAY" '$d + "T00:00:00Z" | fromdate - 86400 | strftime("%Y-%m-%d")')

issues=$(gh issue list -R "$REPO" --state all --limit 1000 --search "created:>=$PREV" \
  --json number,createdAt,state,author,title |
  jq --arg d "$DAY" "[.[] | select(.createdAt | $DAY_OF == \$d)] | sort_by(.createdAt)")
prs=$(gh pr list -R "$REPO" --state all --limit 1000 --search "updated:>=$PREV" \
  --json number,createdAt,mergedAt,state,author,reviews,title |
  jq --arg d "$DAY" "[.[] | select((.createdAt | $DAY_OF == \$d) or ((.mergedAt // \"\") != \"\" and (.mergedAt | $DAY_OF == \$d)))]
    | sort_by(.createdAt)")

echo "# $REPO, journée du $DAY (fuseau ${TZ:-local})"
echo; echo "# Issues ouvertes : $(jq length <<<"$issues")"
jq -r ".[] | \"#\(.number)  \(.createdAt | $HM)  \(.state)  \(.author.login)  \(.title)\"" <<<"$issues"

echo; echo "# PR ouvertes ou mergées ce jour : $(jq length <<<"$prs")"
jq -r ".[] | \"#\(.number)  ouverte \(.createdAt | $HM)  \(.state)  \(if .mergedAt then \"mergée \" + (.mergedAt | $HM) else \"-\" end)  reviews=\(.reviews | length)  \(.author.login)\"" <<<"$prs"
jq -r '[.[] | select(.mergedAt)] | "mergées : \(length), dont sans aucune review : \(map(select(.reviews | length == 0)) | length)"' <<<"$prs"

echo; echo "# Rafales : au moins 2 merges dans la même minute"
jq -r "[.[] | select(.mergedAt)] | group_by(.mergedAt[:16]) | map(select(length >= 2))[]
  | \"\(.[0].mergedAt | $HM | .[:5])  \(length) PR en \((map(.mergedAt | fromdate) | max) - (map(.mergedAt | fromdate) | min)) s, reviews : \(map(.reviews | length) | add)\"" <<<"$prs"

if [ -n "$CLONE" ]; then
  echo; echo "# Commits du jour, toutes branches ($CLONE)"
  git -C "$CLONE" log --all --format='%h %ad %an  %s' --date=format-local:'%H:%M:%S' \
    --since="$DAY 00:00" --until="$DAY 23:59:59" | sort -k2
fi
