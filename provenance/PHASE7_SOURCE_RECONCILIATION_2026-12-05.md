# Phase VII source reconciliation status

Date: 2026-12-05
Related PR: #8
Original archive: phase7-cutoff-scan-001.tar.xz
Original archive size: 31,672 bytes
Expected archive SHA-256: e8e720bcb253ddd9bfd657e42a0902226a5a2dbb07a81c3b39560f1bd78a8b87

## Existing repository artifacts

The repository already contains a separate branch, validation/ctp-autonomous-research, with a Phase-VII reconciliation tree:

- research/ctp-autonomous-research/stage-01-k5-fock/phase7-reconciled/
- research/ctp-autonomous-research/stage-01-k5-fock/n6-acceptance/
- research/ctp-autonomous-research/stage-01-k5-fock/n7-archive-audit/

Its RECONCILIATION.md records that the three optimized Phase-VII source modules match the original archive and the source identities listed in PR #8. Those existing source artifacts are the preferred recovery source; no source regeneration or numerical rerun is required.

## Outstanding provenance discrepancy

The reconciliation record identifies a test-file SHA-256 discrepancy: the test file in the recovered archive differs from the test hash recorded in PR #8's phase7-source-manifest.txt (06243d6d1df12efc970aa07391104621aa0c8c1b09e3cd45f7acb7b00035af20).

These two test versions must remain separately identified until the exact archive test file is restored and compared. The existing reconciliation record also documents the archived 13/13 test result. This is a test-source provenance issue, not a reason to rerun the Phase-VII scientific calculations.

## Scientific status retained

PR #8's recorded results remain finite-volume and finite-mode:

- Common-Nmax=5 all-forward scan through K=5 is nonmonotonic.
- K=3 all-16 CTP validation extends through Nmax=7.
- K=4 and K=5 Fock-cutoff checks are recorded.
- K=4 time-stencil refinement is recorded.
- K=5,Nmax=6 and K=4,Nmax=6 all-16 CTP remain pending.
- No continuum or infinite-volume limit is claimed.

The separate n6-acceptance and n7-archive-audit artifacts should be reviewed and reused where they address these pending checks. Do not repeat calculations already present in those records.

## Acceptance gate for PR #8

Keep PR #8 Draft until the exact Phase-VII test file and the complete native-output/source archive are reconciled against the original archive manifest. The three source modules already present in validation/ctp-autonomous-research should be reused. No new calculation is authorized by this provenance update.


## 2026-12-05 independent source verification and access result

The three source files were fetched from the PR #8 branch in Base64 form, decoded, and independently SHA-256 hashed. Each result matches the Phase-VII source manifest and the same file's Git Blob SHA-1 matches the corresponding blob on the separate `validation/ctp-autonomous-research` branch.

| File | Bytes | SHA-256 | Git Blob SHA-1 |
|---|---:|---|---|
| `src/phase7_fast_ops.py` | 4,397 | `0daf7573ae92d7f16db3f50ae6f6720c4ed399a870eaaa9b6a37c9a6307bb4c8` | `7e96aa96e33d4a0c60061d56fa19ac6b2a68e04b` |
| `src/phase7_forward_batched.py` | 6,957 | `c97a228745da7613ef95b5c6f585dd7f4d3fb29fb1161c9c0ee9c2b7e2ab558d` | `8a3ca103e9e112a0bac309ba0f89f26f3b9bb55e` |
| `src/phase7_batched_ctp.py` | 9,208 | `556131a16e55d1af80d3e2b9b345d50a84c910a97133c6c594df21b83409ee91` | `b8946995f38351ca21cc297af1af8a65eb120894` |

Source recovery is complete. The original source modules are already present in PR #8; do not regenerate or rerun them.

The archive is listed in Library as `/探索新研究方向/phase7-cutoff-scan-001.tar.xz`, size 31,672 bytes. A raw-byte materialization request returned the explicit error that this Project file has no authorized raw-byte materialization path. A search of the connected Google Drive found no duplicate. The recorded archive SHA-256 remains `e8e720bcb253ddd9bfd657e42a0902226a5a2dbb07a81c3b39560f1bd78a8b87`, but it was not independently recomputed from raw bytes in this session.

The exact archived `tests/test_phase7.py` is absent from both PR #8 and the autonomous-research branch; repository commit history for that path is empty. Preserve the two recorded test identities separately:
- PR source manifest: `06243d6d1df12efc970aa07391104621aa0c8c1b09e3cd45f7acb7b00035af20`.
- Existing archive reconciliation record: `3dffa0f668dc400b4fc76b39423c8d5f25773346b6a926db47dfc2059d02690c`.

The Phase-VI dependencies are integrated into main: PR #6 merge commit `ea90774d5866150c22545a96f2e2c90f9d90863e`; PR #7 merge commit `66aa27f31e824348198a7abe58c340c15a23f0a7`. PR #8 correctly targets main and remains Draft.

Existing downstream N6 acceptance and N7 audit results remain separate from the original Phase-VII archive. The N6 CF4 record reports PASS and has already been summarized in RESEARCH_LOG.md. The N7 audit still lacks independent seven signed primitive moments across all 16 branches and a full N7 CF4 all-branch three-stencil/single-vector bridge. No calculation was rerun during this reconciliation.


## 2026-12-05 uploaded original archive verification

The original `phase7-cutoff-scan-001.tar.xz` was uploaded to the conversation and inspected from its mounted raw bytes.

- File size: 31,672 bytes.
- SHA-256: `e8e720bcb253ddd9bfd657e42a0902226a5a2dbb07a81c3b39560f1bd78a8b87`.
- Result: exact match to the recorded archive digest.
- XZ/tar read: PASS; 32 entries total (31 files and one directory).

The original `provenance/phase7-source-manifest.txt` contains nine file identities. All nine extracted files match their recorded SHA-256 values, including the three optimized source modules and the exact archived test:
`tests/test_phase7.py` = `3dffa0f668dc400b4fc76b39423c8d5f25773346b6a926db47dfc2059d02690c`.

The original `results/phase7-cutoff-scan-001/SHA256SUMS.txt` contains 20 entries. All 20 files match their recorded SHA-256 values: 17 native result JSONs, `run-manifest.json`, `summary.json`, and `test-output.txt`. The original test output records 13/13 passing tests.

This resolves the earlier test-hash discrepancy. The `06243d6d...` hash previously quoted in PR #8-side notes is stale; the archive and run manifest both identify the actual test file as `3dffa0f...`.

The run manifest confirms the base commit is `bbad28cd616b39afeac941200e777e06e76879d8`, `main_modified=false`, and three tasks remain explicitly incomplete: K=5,Nmax=6 all-forward matched Fock; K=4,Nmax=6 all-16 CTP; K=6,Nmax=5 all-forward matched Fock. K=6,Nmax=4 is exploratory only; no continuum or infinite-volume limit is claimed.

A fresh local test replay was attempted. The uploaded Phase-VII snapshot omits its two explicitly declared base dependencies, `src/sd_residual.py` and `src/ctp_sd_all_branches.py`, which are pinned to the above base commit and already exist in the repository history. The import therefore failed in the isolated extracted snapshot before the test cases ran. The archived test log remains the original recorded 13/13 PASS; it is not represented as a new local replay.

The uploaded archive has been fully verified locally, but its contents are not yet committed into the PR #8 Git tree. PR #8 remains Draft until the exact test, raw outputs, run manifest, and checksum manifest are committed and fetched back from GitHub for round-trip verification.


## 2026-12-05 GitHub archive transfer and round-trip verification — COMPLETE

The original archive was committed to the PR #8 branch under `provenance/raw-archives/phase7-cutoff-scan-001/` as five binary Git blobs, plus `archive-manifest.json` and a reassembly README.

- Original archive: 31,672 bytes; SHA-256 `e8e720bcb253ddd9bfd657e42a0902226a5a2dbb07a81c3b39560f1bd78a8b87`.
- All five chunks were fetched back from GitHub. For each chunk, byte length, raw SHA-256, and Git Blob SHA-1 match the local original.
- Reassembly of the five fetched chunks yields 31,672 bytes and the exact original archive SHA-256.
- The original archive contains 31 regular files (32 TAR entries).
- The original source manifest passes 9/9 SHA-256 entries.
- The original native-output checksum list passes 20/20 entries (17 result JSON files, run manifest, summary, and test output).
- The exact archived test file is `tests/test_phase7.py`, 6,593 bytes, SHA-256 `3dffa0f668dc400b4fc76b39423c8d5f25773346b6a926db47dfc2059d02690c`. The `06243d6d...` value in the PR-side provenance file is a different/stale manifest identity; the original archive's internal source manifest and native run record identify the test used by the archived 13/13 test run.
- The exact original test source and all 20 native outputs are preserved byte-for-byte inside the committed archive. The archive is the canonical run snapshot.
- No Phase-VII scientific propagation, Hamiltonian evolution, or numerical integration was rerun.

The earlier paragraphs above that state the archive had not yet been transferred or that its digest could not be independently verified are historical checkpoints and are superseded by this completed transfer record.
