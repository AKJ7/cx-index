# Maintaining the index

## Workflows

| Workflow | When | What |
| --- | --- | --- |
| `check` | pull requests | lints the entries and builds them on every system |
| `publish` | a push to `main`, and every day | signs the index, writes the website, deploys both |
| `bump` | every night | a pull request per new upstream release |
| `results` | a merge, and weekly | records where packages build, on the branch `results` |
| `archives` | weekly | reports archives that changed or are gone |

The signature is only valid for 14 days, so `publish` has to run at least that often: after that, cx refuses to
add or update packages from the index, and only what a `cx.lock` has still builds. GitHub turns schedules off in a
repository without commits for 60 days. If that happens, `gh workflow enable publish.yml` and
`gh workflow run publish.yml`.

`bump`, `results` and `archives` each keep issues up to date with what needs a person.

## Settings

`.github/ruleset.json` has the rules for `main`: pull requests only, the job `check` has to pass, no force
pushes. With one maintainer it asks for no approval, because nobody could give one. Set
`required_approving_review_count` to 1 and `require_code_owner_review` to true once there are two.

```sh
gh api -X POST repos/AKJ7/cx-index/rulesets --input .github/ruleset.json
```

The key belongs into the environment `github-pages`, limited to `main`, and not into the repository's secrets,
which every branch's workflows can read:

```sh
gh api -X PUT repos/AKJ7/cx-index/environments/github-pages --input - <<'JSON'
{"deployment_branch_policy": {"protected_branches": false, "custom_branch_policies": true}}
JSON
gh api -X POST repos/AKJ7/cx-index/environments/github-pages/deployment-branch-policies -f name=main
gh secret set CX_INDEX_KEY --env github-pages < index.key
gh secret delete CX_INDEX_KEY
```

## Going live

cx 1.8.0 is released, and cortex's tag `v1`, which the workflows use, exists. What is left:

1. Look through the `check` run of the first packages, the first one on macOS and Windows. Repair what fails, or
   leave the system out with `platforms`. Until the index is published, nobody has the entries in a `cx.lock`, so
   they can still be edited without a new revision. `cx index lint --changed-since` doesn't know that, and refuses
   it for entries that are on `main`.
2. Apply the rules for `main` from the [settings](#settings). The key is in the environment already.
3. `gh workflow enable publish.yml` and `gh workflow run publish.yml`.
4. Check it on a machine without a cx configuration, with an empty cache: `cx search fmt`, then `cx add fmt` and
   `cx build` in a new project.
5. `gh workflow enable bump.yml`, and update the README: "Not launched yet", and what is said about macOS and
   Windows.

The index's URL is in the `cx.lock` of every project that uses it. Moving it needs a redirect from the old one.

## The website

`cx index site` writes it on every publish. Its search also lists the libraries of Conan, vcpkg and xmake, in a
section that says nobody here checked them; that list is as old as the last publish (`gh workflow run
publish.yml` renews it). It isn't signed, and cx never reads it. "Also available in" on a package's page comes
from its name and website; `.github/same.toml` has those that are called something else there. Publishing warns
about lines in it that name nothing any more.

To look at the website before it is published:

```sh
cx index site . public --url http://127.0.0.1:8000 --intro --repository https://github.com/AKJ7/cx-index
python3 -m http.server 8000 --bind 127.0.0.1 --directory public
```

Then open <http://127.0.0.1:8000>. `public/` is ignored by git. This copy has no READMEs (`--readme` downloads
every archive), no advisories (`--advisories <DIR>`, a checkout of cx-advisories) and nothing from Conan, vcpkg and
xmake (`--outside <DIR>`). It is only for looking at: it isn't signed, and it has to be written again after a change.

## When something is reported

- **A package can't be updated.** Usually upstream changed the form of its tags or archives. Run `bump` by hand
  with the package's name and the version, or add the entry yourself.
- **An entry is wrong.** `cx index revise` and a repair in the copy; see CONTRIBUTING.md.
- **A package doesn't build any more.** If a new compiler broke it, look for a newer release first, or repair it
  with a new revision. Else leave the platform out with `platforms`.
- **An archive changed.** Compare the two: another compression is harmless, other files are not. Report the
  latter to upstream. Then add a revision with the new checksum, or one that uses an uploaded release file.
- **An archive is gone.** Yank the version if a newer one exists.
- **A package turns out to be malicious.** Yank every affected version at once, and add an advisory to
  [cx-advisories](https://github.com/AKJ7/cx-advisories). Only malicious or illegal content is ever deleted.

## Copies of archives

`cx index archives --out <DIR>` keeps every archive as `<DIR>/archives/<sha256>`. Uploaded to an object store and
named as `archive-mirror` in `config.toml`, cx uses them when upstream fails. GitHub Pages is too small for them
(1 GB). There is no such store yet; the weekly report shows whether one is worth its cost.
