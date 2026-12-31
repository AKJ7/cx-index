#!/usr/bin/env bash
# report_failures.sh FILE: an issue for each package that doesn't build, from lines of `NAME VERSION PLATFORM`.
# A package has at most one open issue.
set -euo pipefail
[ -s "$1" ] || exit 0
gh label create broken --description "A package that doesn't build" --force >/dev/null
open="$(gh issue list --state open --label broken --limit 1000 --json title --jq '.[].title')"
cut -d' ' -f1 "$1" | sort -u | while read -r name; do
    title="$name doesn't build"
    if grep -qxF -- "$title" <<<"$open"; then continue; fi
    where="$(awk -v name="$name" '$1 == name { print "- " $2 " on " $3 }' "$1")"
    gh issue create --title "$title" --label broken --body "$(printf '%s\n\nThe log: %s/%s/actions/runs/%s\n' \
        "$where" "$GITHUB_SERVER_URL" "$GITHUB_REPOSITORY" "$GITHUB_RUN_ID")" </dev/null
done
