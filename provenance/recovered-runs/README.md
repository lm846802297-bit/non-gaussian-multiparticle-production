# Recovered historical run bundles

This directory indexes Phase IV–VI historical run bundles whose original Library raw-file snapshots were recovered and SHA-256 checked on 2026-12-05.

**Git archive status:** the original raw snapshots remain in the Library. They are not copied into this Git tree yet. A Files text-read projection was tested for Git archival, but post-write SHA-256 checks showed that it did not preserve the raw-file bytes. Those text-projected copies were excluded from this clean documentation branch.

## Bundle status

| Run | Raw Library recovery | Remaining item |
|---|---|---|
| Phase-IV initial composite-source diagnostic | 21/25 checksum entries match; source, tests, environment, manifest, configuration, raw outputs, logs and theory notes match | Four generated Python bytecode cache files |
| Phase-IV high-precision SD run | 19/20 entries match; computational inputs and numerical outputs match | One theory-note revision |
| Phase-IV multi-configuration run | 12/13 entries match; computational inputs and numerical outputs match | One theory-note revision |
| Phase-V multi-configuration run | 18/18 entries match | None |
| Phase-VI all-16-CTP run | 18 entries match; source, tests, environment, manifest, dependency, test log and primary outputs match | Two supplementary raw outputs |
| Phase-VI-A K/Fock extension | All 28 final checksum entries match | Duplicate run-manifest entry in final checksum list |

## Integrity rules

- Original Library raw-file snapshots are the canonical recovered bytes until a byte-preserving Git archive passes post-write hash verification.
- Do not treat a text-projected copy as an exact raw snapshot.
- Original run manifests and checksum lists remain unchanged.
- Missing files and duplicate manifest entries remain explicitly recorded.
- Do not rerun a calculation whose exact computational source, tests, environment and native outputs have been recovered.
- Any future calculation must use a new immutable run ID and a new manifest/checksum set.

See [Phase IV–VI recovery results](../PHASE4_PHASE6_RECOVERY_RESULTS_2026-12-05.md) for per-file hashes and dispositions.
