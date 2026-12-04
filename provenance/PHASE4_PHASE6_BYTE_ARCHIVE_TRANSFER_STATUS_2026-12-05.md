# Phase IV–VI byte-preserving archive transfer

Date: 2026-12-05
Branch: `provenance/phase4-phase6-byte-recovery-20261205`
Base: `main` at `22bd6b5f6a7b1c12907bc25c7ea722101a6d11c6`

## Transfer status

<badge>Complete</badge>

The canonical raw recovery archive is uploaded to this repository and has passed a full GitHub round-trip verification.

- Archive: `ngmp-canonical.tar.xz`
- Size: 66,648 bytes
- SHA-256: `16c5fc0dcb439b7e367036796cd98f9925f027856ec4c5d385ab8e075aa40271`
- Archive contents: 121 regular files and 40 directories (161 tar entries).
- Repository directory: `provenance/raw-archives/phase4-phase6-2026-12-05/`
- Manifest: `archive-manifest.json`

The archive was split into five chunks. All five chunks were uploaded as Git blobs, fetched back from GitHub using base64 encoding, decoded, and checked independently. For every chunk, the byte length, raw SHA-256, and Git blob SHA-1 match the local original exactly.

The five verified GitHub chunks were reassembled locally in their recorded order. The reconstructed archive:

1. has SHA-256 `16c5fc0dcb439b7e367036796cd98f9925f027856ec4c5d385ab8e075aa40271`;
2. is byte-identical to the canonical local archive (`cmp` passed);
3. passes `xz -t`;
4. lists 161 tar entries, comprising 121 regular files and 40 directories.

The archive manifest records all five chunk hashes, Git blob IDs, byte lengths, and the round-trip result. The upload commit was `17d86dd6fb1240badc70a3c617cc1c874cb9d704`; the manifest verification update is recorded in the current branch history.

## Original-run checksum disposition

| Bundle | Original checksum lines | Unique original paths | Exact recovery | Remaining unique paths |
|---|---:|---:|---:|---:|
| Phase-IV initial composite-source diagnostic | 25 | 25 | 17 Library + 3 Git history | 5 |
| Phase-IV high-precision `phase4-sd-001` | 20 | 20 | 19 | 1 |
| Phase-IV multi-configuration | 13 | 13 | 12 | 1 |
| Phase-V multi-configuration | 18 | 18 | 18 | 0 |
| Phase-VI all-16-CTP | 20 | 19 | 17 | 2 |
| Phase-VI-A K/Fock extension | 28 | 27 | 27 | 0 |

Across the six bundles, 110 unique raw-file paths are preserved with matching SHA-256 values, three additional Phase-IV initial files are independently verified from Git history, and nine unique original paths remain unavailable. These nine are:

- Phase-IV initial: the environment snapshot and four generated Python bytecode cache files.
- Phase-IV high-precision: the exact theory-note revision `theory/09-numerical-six-point-source-and-sd-residual.md`.
- Phase-IV multi-configuration: the exact theory-note revision `theory/10-multi-configuration-sd-validation.md`.
- Phase-VI: `all16-n8-hhalf.json` and `quick-n6.json`.

The three Phase-IV initial Git-history recoveries match the original recorded SHA-256 values:

- `src/ctp_all_components.py`: `86471a0aa8577312438a8f90d79190b62fe1c8231f56c1d682b816138c73cea0`
- `tests/test_ctp_all_components.py`: `0569badefa2cd2d1102afd4be8128e93db5a45cb7b5c1bd2d7f4054209ca094c`
- `theory/07-all-16-ctp-four-point-components.md`: `ebdfe01c855b2f4bb114beafaac799bb3bca077bea674cb7176e48cebadfff70`

The recovery index retains both the original Library-missing records and separate Git-history recovery records for these three paths. Effective counts are deduplicated by original path. The Phase-VI checksum list repeats `summary.json`; the Phase-VI-A final checksum list repeats `run-manifest.json`. These duplicate historical checksum lines are preserved as recorded.

## Scientific disposition

No Phase-IV, Phase-V, Phase-VI, or Phase-VI-A calculation was rerun. No original numerical result, run manifest, or checksum was edited. The Phase-VI momentum-cutoff sequence remains nonmonotonic; no continuum or infinite-volume limit is claimed.

## Next stage

The byte-preserving archive task is complete. PR #19 can now be reviewed for merge. The remaining missing historical items are listed above; they do not block archival of the recovered files. Phase VII remains a separate open archive task in PR #8.
