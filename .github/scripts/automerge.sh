#!/usr/bin/env bash
# Merges updates without a review when all of this is true:
#   - the package is listed in .github/automerge.txt;
#   - bump.yml opened the pull request at least three days ago, so a bad release has time to be noticed;
#   - it only adds lines, to that package's file: no overlay, no other package;
#   - it is a patch release (1.2.3 to 1.2.4), and every check passed.
set -euo pipefail
merged=""
while read -r name; do
    pr="$(gh pr list --state open --head "bump/$name" --author "app/github-actions" \
        --json number,createdAt,headRefOid,files,isCrossRepository \
        --jq '.[] | select(.isCrossRepository | not) | select(.createdAt < (now - 3 * 86400 | todate))
              | select((.files | length) == 1 and .files[0].deletions == 0)
              | "\(.number) \(.headRefOid) \(.files[0].path)"' </dev/null | head -n 1)"
    [ -n "$pr" ] || continue
    read -r number commit file <<<"$pr"
    [ "${file##*/}" = "${name##*/}" ] || continue
    git fetch --quiet origin "$commit" </dev/null
    newest() { git show "$1:$file" | sed -n 's/^version = "\(.*\)"/\1/p' | tail -n 1; }
    old="$(newest "$MAIN")" new="$(newest "$commit")"
    [ "${old%.*}" = "${new%.*}" ] || continue
    if git show "$commit:$file" | tac | sed '/^\[\[version\]\]/q' | grep -q '^\[version.overlay\]'; then continue; fi
    gh pr checks "$number" --required </dev/null || continue
    gh pr merge "$number" --squash --match-head-commit "$commit" </dev/null
    merged=1
done < <(grep -vE '^(#|$)' .github/automerge.txt || true)
# A merge by a workflow starts no other workflow.
if [ -n "$merged" ]; then gh workflow run publish.yml; fi
