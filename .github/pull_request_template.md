<!-- One package per pull request. CONTRIBUTING.md has the rules. -->

- [ ] The name is vcpkg's, and the index doesn't have the library under another one.
- [ ] The archive is upstream's release or tag, not a branch or a fork.
- [ ] `options` only turn off tests, examples, documentation and tools.
- [ ] Every overlay says why it is needed.
- [ ] A repair is a new `revision` (`cx index revise`), and a comment says what was wrong.
- [ ] `cx index lint --changed-since origin/main` and `cx index check <NAME>` pass.
