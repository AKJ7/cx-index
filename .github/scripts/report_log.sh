#!/usr/bin/env bash
# report_log.sh LABEL TITLE LOG HINT: keeps one open issue with the warnings of a log, and closes it when there
# are none.
set -euo pipefail
label="$1" title="$2" log="$3" hint="$4"
warnings="$(sed -n 's/^warning: /- /p' "$log")"
issue="$(gh issue list --state open --label "$label" --json number --jq '.[0].number // empty')"
if [ -z "$warnings" ]; then
    if [ -n "$issue" ]; then gh issue close "$issue" --comment "Nothing is left on this list."; fi
    exit 0
fi
body="$(printf '%s\n\n%s\n\nLast run: %s/%s/actions/runs/%s\n' "$warnings" "$hint" \
    "$GITHUB_SERVER_URL" "$GITHUB_REPOSITORY" "$GITHUB_RUN_ID")"
# An issue's text can have 65536 characters.
body="${body:0:60000}"
if [ -n "$issue" ]; then
    gh issue edit "$issue" --body "$body"
else
    gh label create "$label" --force >/dev/null
    gh issue create --title "$title" --label "$label" --body "$body"
fi
