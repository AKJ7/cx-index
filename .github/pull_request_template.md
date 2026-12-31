<!-- One package per pull request. CONTRIBUTING.md has the rules. -->

- [ ] The name is vcpkg's, and the index doesn't have the library under another one.
- [ ] The archive is upstream's release or tag, not a branch or a fork.
- [ ] `options` only turn off tests, examples, documentation and tools.
- [ ] Every overlay says why it is needed.
- [ ] `cx index lint --changed-since origin/main` and `cx index check <NAME>` pass.
