# A package index for cx

> **Not launched yet.** The index is being set up: it has no packages, and isn't published anywhere.

This is the index of [cx](https://github.com/AKJ7/cortex), a package manager and build tool for C and C++.

One file per package (`fm/t/fmt`), with one entry per version: where upstream's archive is, its SHA-256,
and the CMake options and targets a project needs. `overlays/` has files that are added to an archive.

## Adding a package

```sh
cx index import vcpkg <vcpkg>/ports <NAME>       # or: cx index import conan <recipes> <NAME>
cx index check <NAME>                            # builds it as a user would
```

Read the entry, take care of its `# TODO:` lines, and open a pull request. It is built on Linux, macOS and
Windows. A version that is published is never changed, only yanked (`yanked = true`): projects have its
checksum in their `cx.lock`.

## Updates

Every night, `.github/workflows/bump.yml` looks for upstream's new releases and opens a pull request for
each. `.github/CODEOWNERS` says who reviews which package.

## Publishing

A push to `main` signs the index and publishes it, with its website, on GitHub Pages:

1. In the repository's settings, set Pages to deploy from GitHub Actions, and allow Actions to create pull
   requests.
2. Make a key with `cx index keygen --out index.key`. Store the file's text as the secret `CX_INDEX_KEY`,
   keep the file somewhere safe, and give the public key it prints to your users.

```toml
# ~/.config/cx/config.toml
[registries.default]
index = "https://<OWNER>.github.io/<REPOSITORY>"
keys = ["ed25519:..."]
```
