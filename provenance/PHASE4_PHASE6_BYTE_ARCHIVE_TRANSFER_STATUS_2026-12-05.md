# Phase IV–VI byte-preserving archive transfer

Date: 2026-12-05
Branch: `provenance/phase4-phase6-byte-recovery-20261205`
Base: `main` at `22bd6b5f6a7b1c12907bc25c7ea722101a6d11c6`

## Current transfer status

The raw Library snapshots have been materialized in the ChatGPT Linux environment and individually checked against the original SHA-256 lists. A canonical recovery bundle was assembled locally:

- File: `ngmp-canonical.tar.xz`
- Size: 66,648 bytes
- SHA-256: `16c5fc0dcb439b7e367036796cd98f9925f027856ec4c5d385ab8e075aa40271`
- Contents: 121 files, including original checksum lists, preserved run files, a recovery index, and a README.

A GitHub byte-transfer test succeeded for the first compressed archive chunk. Its Git blob SHA-1 is `a5f34a21025545da515b6f2b111a74186b4376b2`, exactly matching the local `git hash-object` value. This establishes that GitHub's base64 blob path can preserve arbitrary binary bytes.

The complete five-chunk upload has not yet been completed. Therefore the archive is **not yet present in this repository**, and this branch is a transfer checkpoint only. Do not merge it as a completed raw archive.

## Original-run checksum disposition

| Bundle | Exact checksum entries | Remaining entries |
|---|---:|---|
| Phase-IV initial composite-source diagnostic | 20/25 | environment text and four generated Python bytecode cache files |
| Phase-IV high-precision `phase4-sd-001` | 19/20 | one exact theory-note revision |
| Phase-IV multi-configuration | 12/13 | one exact theory-note revision |
| Phase-V multi-configuration | 18/18 | none |
| Phase-VI all-16-CTP | 18/20 | `all16-n8-hhalf.json`, `quick-n6.json` |
| Phase-VI-A K/Fock extension | 28/28 | none |

The three Phase-IV initial files recovered from Git history match the original recorded SHA-256 exactly:

- `src/ctp_all_components.py`: `86471a0aa8577312438a8f90d79190b62fe1c8231f56c1d682b816138c73cea0`
- `tests/test_ctp_all_components.py`: `0569badefa2cd2d1102afd4be8128e93db5a45cb7b5c1bd2d7f4054209ca094c`
- `theory/07-all-16-ctp-four-point-components.md`: `ebdfe01c855b2f4bb114beafaac799bb3bca077bea674cb7176e48cebadfff70`

These are separately identified as Git-history recoveries in the local canonical index; they are not claimed as Library raw-file materializations.

## Scientific disposition

No Phase-IV/V/VI/VI-A calculation was rerun. No original checksum was edited. The Phase-VI momentum-cutoff sequence remains nonmonotonic; no continuum or infinite-volume limit is claimed.

## Next transfer operation

Upload the remaining four compressed chunks as base64 Git blobs. For each chunk, compare the returned Git blob SHA-1 against the locally recorded `git hash-object` value. Then create a recovery tree containing all five chunk blobs plus this index, fetch the blobs back, reconstruct the archive, and verify the complete archive SHA-256 above. Only after that round-trip check should a PR be opened and considered for merge.
