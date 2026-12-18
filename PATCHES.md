# Local patches on top of Spack v1.2.3

This branch (`v1.2.3-patched`) is upstream Spack `v1.2.3` (be8513b) plus the
patches below, one commit each, applied in this order. This file is added by
the last commit of the series.

Commit hashes change when the series is rebased: identify a patch by its
commit subject. When adding, dropping or rebasing a patch, update this table
in the same change.

| # | Commit subject | What it does | Source | Upstream status | Port notes |
|---|----------------|--------------|--------|-----------------|------------|
| 1 | repo: clone package repositories per URL and commit, add `spack repo gc` | Git package repositories without an explicit `destination` get one immutable clone per URL and commit; refs are resolved once and recorded; `spack repo update` re-resolves; `spack repo gc` removes clones no config or environment uses | local patch | not upstream | applied cleanly on v1.2.3 |
| 2 | Allow uninstalling specs whose repository is no longer configured | `spack uninstall` / `spack gc` no longer fail with "Unknown namespace" for specs from a repository that is no longer registered | backport | partial backport of spack/spack#52743, plus catching `UnknownEntityError` in `Spec._provides_virtual` | applied cleanly on v1.2.3 |
| 3 | concretizer: add opt-in minimal version selection | New `concretizer:version_selection: newest\|minimal`; with `minimal`, non-root, non-runtime nodes with an imposed lower bound get the oldest version satisfying all constraints (like Go's MVS). Default unchanged | local patch, written against develop | not upstream | ported by hand: `self.gen.fact(fn.pkg_fact(...))` and `spack.config.CONFIG` instead of newer helpers; `weight_shifted` hunk dropped (rule absent in v1.2.3); `ConcreteVersion` annotation replaced by `Union[GitVersion, StandardVersion]` |

## Tests run (2026-12-18)

- `lib/spack/spack/test/concretization/version_selection.py`,
  `lib/spack/spack/test/cmd/uninstall.py`, `lib/spack/spack/test/projections.py`: 32 passed
- `lib/spack/spack/test/cmd/repo.py`, `lib/spack/spack/test/repo.py`,
  `lib/spack/spack/test/concretization/core.py`: 650 passed

## Moving to a new release

```
git fetch upstream tag vX.Y.Z
git rebase --onto vX.Y.Z v1.2.3 v1.2.3-patched
```

Record any conflict resolution in the "Port notes" column.
