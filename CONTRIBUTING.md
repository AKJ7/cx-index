# Contributing to the index

You need [cx](https://github.com/AKJ7/cortex) 1.8.0 or newer, git, a C++ compiler, and a checkout of
[vcpkg](https://github.com/microsoft/vcpkg) or
[conan-center-index](https://github.com/conan-io/conan-center-index) to import from.

## Adding a package

```sh
cx index import vcpkg <vcpkg>/ports <NAME>       # or: cx index import conan <recipes> <NAME>
```

Read the new entry, follow the rules below, and then:

```sh
cx index lint --changed-since origin/main        # what is missing or wrong
cx index check <NAME>                            # builds it as a user would
```

Open a pull request with **one package**. It is built on Linux (GCC and Clang), macOS and Windows. Dependencies
that the index doesn't have yet go first, each in a pull request of its own.

## What can be listed

Libraries and tools for C and C++ that have tagged releases, a license that allows redistribution, and
somebody upstream who still looks after them. They don't have to be popular.

## Rules for an entry

- **Name:** the one vcpkg uses. There is one name per library; another spelling is refused.
- **Archive (`url`):** a release file that upstream uploaded, if it builds; else GitHub's or GitLab's archive
  of the tag. Never a branch or a fork. Uploaded files are better because their bytes never change.
- **Version:** upstream's. If it isn't a semantic version, `upstream-version` has the original.
- **`description`, `license`, `targets` and `published`** are required. `license` is an SPDX expression.
  `published` is when the version enters this index, not when upstream released it.
- **`homepage`** is the library's website. Leave it out when that is its repository, which comes from `url`.
- **`options`** turn off tests, examples, documentation and tools. They don't change what the library does.
- **Dependencies** are packages of this index. What a library would find on the system by chance is turned off,
  or listed as a dependency. If upstream looks for a listed dependency with a plain `find_package`, CMake finds
  the system's copy instead of the index's; [`libpng`](li/bp/libpng) shows a way around it. Upstream code that
  asks `if(NOT TARGET ...)` first works as it is, such as [`spdlog`](sp/dl/spdlog).
- **`header`** names the header to include, if `cx index check` doesn't find the right one.
- **`platforms`** only if it doesn't build everywhere, with a comment that says why.
- **`# TODO:` lines** come from the import. Solve each, or replace it with a comment that says why it doesn't
  matter.

## Published versions don't change

Projects have the entry in their `cx.lock`. Only `yanked`, `platforms`, `description`, `license`, `homepage` and
`header` can change later. To repair anything else, such as an option, a target or the overlay, run

```sh
cx index revise <NAME>@<VERSION>
```

and make the repair in the copy it adds, with a comment that says what was wrong. The copy is the version's next
`revision`: new projects and `cx update` take it, and the published entry stays as it is. Set `yanked = true` only
for a version nobody should use any more.

## When a library doesn't build as it is

Common causes that need no overlay:

- **"Compatibility with CMake < 3.5 has been removed":** add `CMAKE_POLICY_VERSION_MINIMUM = "3.5"` to `options`.
- **The header isn't found:** name the right one in `header`. If upstream's target doesn't pass on its include
  directory, it does need an overlay.
- **The library needs a newer standard than C++17:** set `language = "c++"` and, for example, `standard = 20`.
- **CMake downloads something** (`FetchContent`, CPM, a git clone): turn it off in `options`, and list the library
  as a dependency. Nobody checks such downloads, and they fail offline.
- **Files are missing that upstream has as git submodules:** GitHub's archive of a tag leaves them out. Look for a
  release file that upstream uploaded.

Else use the first of these that works:

1. **Upstream's CMake with `options`.**
2. **An overlay `CMakeLists.txt` that points at upstream's,** when that one is in a subdirectory.
   [`lz4`](3/l/lz4) is an example.
3. **An overlay `cx.toml`** (with `build = "cx"`), when upstream has no CMake or users need features.
   [`xxhash`](xx/ha/xxhash) is an example.
4. **Changed sources,** only for a fix that upstream has accepted.

`cx index overlay <NAME>` writes the `CMakeLists.txt` of a library that has none, and brings the entry's checksums
up to date after you edited an overlay. If your overlay lists the library's source files itself, `cx index check`
links all of them and names what nothing defines, so a missing file is found. If users have to define such a symbol
themselves, set `link-all = false` in the entry, with a comment that says which.

Every overlay is copied for each new version, so keep it small. Say in a comment why it is needed, with a link to
upstream's issue if there is one. Leave out patches that only matter to vcpkg, such as those for install paths.

Features use upstream's names, and only add things: `cx index check --feature-sets` builds with none and with all.

## Looking after a package

To review a package's updates, add yourself to [.github/CODEOWNERS](.github/CODEOWNERS). If you are one of
the library's authors, you are especially welcome. Owners can also list a package in
[.github/automerge.txt](.github/automerge.txt), so that its patch releases merge without a review.

The maintainers try to answer pull requests within a week. A package that stays broken for three months and has
no owner gets no new versions; the ones it has stay.
