# Recovered historical run bundles

This directory indexes the Phase IV–VI historical run bundles whose exact original Library snapshots were recovered and SHA-256 checked on 2026-12-05.

**Archive status:** the original raw-file snapshots remain in the Library staging area. They have not yet been copied into Git because the available text-reading path can return a text projection that differs byte-for-byte from the raw materialized file. A GitHub text write must not be represented as an exact raw snapshot until its post-write SHA-256 matches the original checksum.

## Bundles

| Run | Recovery result | Remaining item |
|---|---|---|
| Phase-IV initial composite-source diagnostic | 21/25 checksum entries match; source, tests, environment, run manifest, configuration, raw numerical outputs, test log and theory notes match | Four generated Python bytecode cache files are absent |
| Phase-IV high-precision SD run | 19/20 entries match; all computational files and native outputs match | One historical theory-note revision |
| Phase-IV multi-configuration run | 12/13 entries match; all computational files and native outputs match | One historical theory-note revision |
| Phase-V multi-configuration run | 18/18 entries match | None |
| Phase-VI all-16-CTP run | 18 entries match; exact source, tests, environment, manifest, dependency, test log and primary outputs recovered | Two supplementary raw outputs |
| Phase-VI-A K/Fock extension | All 28 final checksum entries match | Duplicate run-manifest entry in the final checksum list |

## Integrity rules

- The original Library raw-file snapshots are the canonical recovered bytes until a byte-preserving Git archive has passed post-write hash verification.
- Do not treat a text-projected copy as an exact raw snapshot.
- Preserve original run manifests and checksum lists; do not rewrite historical hashes to match later source versions.
- Missing files and duplicate manifest entries remain explicitly recorded.
- Do not rerun a calculation when its exact computational inputs, environment and native outputs have been recovered.
- Any new calculation must use a new immutable run ID and a new manifest/checksum set.

See [Phase IV–VI recovery results](../PHASE4_PHASE6_RECOVERY_RESULTS_2026-12-05.md) for the per-file hashes and dispositions.
