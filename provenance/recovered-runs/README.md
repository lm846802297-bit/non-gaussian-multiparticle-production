# Recovered historical run bundles

This directory stores byte-exact historical execution snapshots recovered from the original ChatGPT Library uploads on 2026-12-05. It preserves the original run files without overwriting the current project source tree.

Each bundle uses an `original-tree/` directory that preserves the original project-relative paths. Its original run manifest and checksum list are retained byte-for-byte.

## Bundles

| Run | Bundle path | Recovery status |
|---|---|---|
| Phase-IV initial composite-source diagnostic | [phase4-ctp-sd-residual-001](phase4-ctp-sd-residual-001/original-tree/) | Source, tests, environment, run manifest, configuration, native results, logs and theory notes recovered; four generated Python bytecode cache files are not present in Library |
| Phase-IV high-precision SD run | [phase4-sd-001](phase4-sd-001/original-tree/) | 19/20 checksum entries recovered; exact theory-note snapshot remains unavailable |
| Phase-IV multi-configuration run | [phase4-multiconfig-001](phase4-multiconfig-001/original-tree/) | 12/13 checksum entries recovered; exact theory-note revision remains unavailable |
| Phase-V multi-configuration run | [phase5-multiconfig-sd-001](phase5-multiconfig-sd-001/original-tree/) | 18/18 checksum entries recovered |
| Phase-VI all-16-CTP run | [phase6-ctp-sd-001](phase6-ctp-sd-001/original-tree/) | Source, tests, environment, manifest, dependency, test log and primary CTP/K-scan outputs recovered; two supplementary raw outputs remain unavailable |
| Phase-VI-A K/Fock extension | [phase6-kcut-extension-001](phase6-kcut-extension-001/original-tree/) | All 28 final checksum entries recovered; the final checksum list has a duplicate run-manifest entry |

## Integrity rules

- The files in these bundles are historical source/output snapshots, not replacements for current `src/`, `tests/`, or `results/` paths.
- Original run manifests and checksum files are retained exactly as recovered.
- No historical hash is rewritten to match a later source revision.
- Missing files remain explicitly identified; no substitute is silently renamed as an exact historical file.
- A recovered run is not recalculated solely because its original source differs from current main.
- Any future recalculation must use a new immutable run ID and a new manifest/checksum set.

See [Phase IV–VI recovery results](../PHASE4_PHASE6_RECOVERY_RESULTS_2026-12-05.md) for per-file hashes and dispositions.
