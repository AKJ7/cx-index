# The signing key

Every file of the published index has a signature by the index's key. Its public half is built into cx
(`default_registry.hpp` in cortex), so whoever has the secret half can publish packages to every cx user.

- **In use:** the secret `CX_INDEX_KEY`, in the environment `github-pages` of this repository.
- **Offline copy:** held by the maintainers. Where it is, and who can reach it, is written down outside this public
  repository. At least two people should be able to.
- **Spare key:** make a second key before a cx release, keep it offline only, and add its public half to
  `kDefaultRegistryKeys`. If the first key is lost, the index can then be signed with the spare one at once.
  Versions of cx that were released without it don't know it.

```sh
cx index keygen --out spare.key      # prints the public key; the file is the secret
```

## Changing the key, without haste

1. Add the new public key to `keys` in `config.toml`. Clients trust it once they have read that file, signed with a
   key they know.
2. Sign with both keys. A signature file can hold several signatures, one per line.
3. Release a cx that has the new key built in.
4. Stop signing with the old key when hardly anybody uses a cx that only knows that one. This takes a year or
   more.

## If the key has leaked

Old versions of cx trust it until they are updated, so a new key alone doesn't help.

1. Delete the secret, disable `publish`, and look through the deployments for one that nobody started.
2. Publish the index again from `main`, signed with the spare key. Within a day at most, it is newer than
   anything the thief signed, and cx goes on with it.
3. Release a cx without the leaked key.
4. Announce it, in cortex's release notes and as a security advisory: users have to update cx, and to compare the
   packages they added since the leak with the index's history.

## If the key is lost

Sign with the spare key. Without one, users need a new cx before they can use the index again.
