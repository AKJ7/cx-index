#!/usr/bin/env bash
# A pull request for each package file that `cx index bump` changed. Needs $MAIN, the branch to propose them to.
set -euo pipefail
here="$(mktemp -d)"
cp "$(dirname "$0")/cmake_changes.py" "$here/" # switching branches must not change it
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
for file in $(git diff --name-only); do
    case "$file" in
        scopes/*) name="${file#scopes/}" ;;
        *) name="${file##*/}" ;;
    esac
    branch="bump/$name"
    git checkout --quiet -B "$branch" "$MAIN"
    git add -- "$file"
    if [ -d "overlays/${name/\//.}" ]; then git add -- "overlays/${name/\//.}"; fi
    version="$(git diff --cached -- "$file" | sed -n 's/^+version = "\(.*\)"/\1/p' | tail -n 1)"
    new="$(git diff --cached -- "$file" | sed -n 's/^+url = "\(.*\)"/\1/p' | tail -n 1)"
    old="$(git show "$MAIN:$file" | sed -n 's/^url = "\(.*\)"/\1/p' | tail -n 1)"
    git commit --quiet -m "$name $version"
    # The same update may be waiting for its review since yesterday; only its `published` differs then.
    if git rev-parse --quiet --verify "origin/$branch" >/dev/null &&
        [ "$(git show "origin/$branch:$file" | grep -v '^published = ')" = "$(grep -v '^published = ' "$file")" ]; then
        continue
    fi
    git push --quiet --force origin "$branch"
    {
        printf 'Upstream released %s. The entry is a copy of the last one, so check that its options, dependencies' "$version"
        printf ' and overlay still fit.\n\nHow the top `CMakeLists.txt` changed:\n\n```diff\n'
        python3 -I "$here/cmake_changes.py" "$old" "$new"
        printf '```\n'
    } > "$here/body.md"
    gh pr create --head "$branch" --title "$name $version" --body-file "$here/body.md" ||
        gh pr edit "$branch" --title "$name $version" --body-file "$here/body.md"
    gh workflow run check.yml --ref "$branch"
done
git checkout --quiet --force --detach "$MAIN"
rm -r "$here"
