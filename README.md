# A package index for cx

> **Not launched yet.** The first 534 packages are here, but the index isn't published, so `cx add` can't use it
> yet. Use cx 1.8.0 or newer.

This is the index of [cx](https://github.com/AKJ7/cortex), a package manager and build tool for C and C++.
cx uses it without any setup:

```sh
cx add fmt
```

Its website, with a page per package, is <https://akj7.github.io/cx-index>.

One file per package (`3/f/fmt`), with one entry per version: where upstream's archive is, its SHA-256,
and the CMake options and targets a project needs. `overlays/` has files that are added to an archive.
Nothing here is upstream's source code, and nothing is built in advance.

## What's in it

534 libraries, mostly in their newest version: from small headers to `boost`, `openssl`, `curl`, `protobuf`,
`sqlite3`, `sdl3` and `imgui`. gRPC is still missing.

- **Linux:** every package was built with GCC, and most with Clang too. `rxcpp` needs GCC.
- **macOS and Windows:** not confirmed yet. Where a package is known not to build, its entry says so in
  `platforms`, and `cx add` warns. `openssl`, `curl` and the packages that need them are for Linux and macOS only.
- **Optional parts** of some libraries are turned off. A comment in the entry says which.

**Use cx 1.8.0 or newer.** cx 1.7.0 can read the index too, but a project that lists two packages of which one uses
the other, such as `sqlitecpp` and `sqlite3`, can fail to link there with "undefined reference". On macOS,
`sdl3-image` doesn't link with it either.

## Adding or fixing a package

See [CONTRIBUTING.md](CONTRIBUTING.md). To ask for a package, open an issue.

## What to rely on

- **Versions don't change.** A published entry can be yanked, but not edited or removed, so a `cx.lock`
  keeps working. A repair is a new `revision` of it, which you get with `cx update`.
- **The index is signed,** and cx checks every archive against the checksum in it. cx also refuses old copies of
  the index, and one that wasn't signed for 14 days.
- **Archives come from upstream.** If a project deletes a release, new machines can't download it. If you
  can't accept that, commit your dependencies with `cx vendor` or
  [use a mirror](https://github.com/AKJ7/cortex/blob/master/docs/src/registries.md#mirrors).
- **Being listed isn't a security review.** Known vulnerabilities are collected in
  [cx-advisories](https://github.com/AKJ7/cx-advisories), which covers only some packages. A clean
  `cx audit` doesn't prove that a package is safe.

## Looking after it

[docs/maintaining.md](docs/maintaining.md) describes the workflows and settings, and
[docs/key.md](docs/key.md) the signing key.
