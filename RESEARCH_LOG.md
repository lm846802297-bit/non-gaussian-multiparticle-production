
## 2026-11-22 — Phase IV multi-configuration SD validation

- Repeated the direct projected six-field-source calculation at four noncoincident all-forward spacetime configurations, holding m=1, L=20, Kcut=1, lambda0=0.1, T=1, Nmax=8 fixed.
- Relative SD residuals: A reference 6.12712e-6; B common spatial translation 6.13134e-6; C changed times/separations 6.10741e-6; D earlier pulse region 5.37600e-6.
- A common spatial translation by 2.3 leaves F4c, M33, and the connected composite source invariant to relative differences below 2.1e-13.
- Halving the time stencil from 0.003125 to 0.0015625 reduces the reference residual to 1.89285e-6.
- Increasing Nmax from 8 to 10 changes the reference F4c, M33, and connected source by less than 3e-9 relative.
- Five dedicated tests pass. The test suite checks residuals across configurations, translation invariance, time-step refinement, Fock-cutoff refinement, and cancellation of the two SD equation terms.
- The result remains Kcut=1 and all-forward only; no continuum or all-contour source validation is claimed.

## 2026-12-05 — Phase IV / Phase VI provenance integrity audit

- Recomputed SHA-256 from the exact committed Git blob contents for the Phase-IV and Phase-VI source, test, environment, run-manifest, and representative raw-result files.
- Found that the Phase-IV run manifests and external checksum files are internally consistent but several recorded source/test/environment/output hashes do not match the current Git files.
- Found the same issue in Phase-VI PR #6: source, test, environment, run-manifest, and raw-output hashes differ from current committed contents; the checksum list repeats the summary entry.
- The Phase-IV source and test paths were first committed in the Phase-IV implementation commit; the current committed files do not match the run-time hashes. The exact byte snapshots used by the archived runs are not identified in the current Git history.
- Preserved all original numerical files and hashes. No hash was rewritten to make the current tree appear to match the old run.
- Phase IV outputs remain historical diagnostics pending source-to-result recovery. Phase VI PR #6 remains Draft / unmerged. A new source-pinned run with a complete manifest is the recovery path if the original snapshots cannot be restored.
- Detailed evidence: [PHASE4_PHASE6_INTEGRITY_AUDIT_2026-12-05.md](provenance/PHASE4_PHASE6_INTEGRITY_AUDIT_2026-12-05.md).


## 2026-12-05 — Phase VI-A / Phase VII backlog review

- Phase VI-A PR #7 was checked against its committed source, test, environment, run manifest, raw outputs, and SHA256 list. Multiple hashes do not match current Git content; its test-output hash describes an empty file while the committed file is 1,037 bytes. PR #7 remains Draft / unmerged.
- Phase VII PR #8 was checked against its claimed archive. It currently contains only a summary, input, environment/source-manifest notes, and theory document; the referenced implementation source files, test file, raw result JSONs, run manifest, and SHA256 list are absent. PR #8 remains Draft / unmerged.
- Both PRs depend on the Phase-VI parent PR #6, which remains under the same provenance hold.
- Detailed hash and file-presence evidence is recorded in [PHASE4_PHASE6_INTEGRITY_AUDIT_2026-12-05.md](provenance/PHASE4_PHASE6_INTEGRITY_AUDIT_2026-12-05.md).


## 2026-12-05 — Phase IV–VI original Library snapshot recovery

- Recovered the Phase-IV initial composite-source diagnostic from Library: 21/25 checksum entries match; exact source, tests, environment, run manifest, configuration, numerical outputs, logs, and theory notes match. Four generated Python bytecode cache files are absent.
- Recovered the Phase-IV high-precision SD run: 19/20 entries match; exact computational files and native outputs match. One historical theory-note revision remains unavailable.
- Recovered the Phase-IV multi-configuration run: 12/13 entries match; exact source, tests, environment, manifest, and all numerical configurations/refinements match. One theory-note revision remains unavailable.
- Recovered Phase-V multi-configuration run: all 18 checksum entries match, including source, tests, environment, manifest, theory note, logs, and native outputs.
- Recovered Phase-VI all-16-CTP source, tests, environment, manifest, Phase-IV dependency source, test log, primary CTP outputs, and K=1..3 scan outputs. Two supplementary outputs remain unlocated; the original checksum file repeats the summary entry.
- Recovered Phase-VI-A K/Fock extension: all 28 final checksum entries match. The final checksum list repeats the run-manifest entry; an earlier checksum variant with an empty-file test-output hash is superseded by the final snapshot.
- A GitHub write attempt through the Files text-read projection did not preserve raw-byte SHA-256. Those text-projected copies were excluded from the clean recovery PR. Original Library raw files remain canonical until a byte-preserving Git transfer passes post-write hash verification.
- No recovered calculation was rerun. See [PHASE4_PHASE6_RECOVERY_RESULTS_2026-12-05.md](provenance/PHASE4_PHASE6_RECOVERY_RESULTS_2026-12-05.md) and merged PR #16.

## 2026-12-05 — Phase VI original-byte restoration and independent regression replay

- Restored the original Phase-VI source, test, environment, run manifest, primary CTP outputs, K=1..3 scan outputs, original checksum list, and original test log from the Library snapshot.
- All 18 restored Git blobs (17 unique computational files plus the checksum list) match the local original git hash-object SHA-1 values exactly.
- The original SHA-256 list contains 20 lines and 19 unique paths; 18 lines (17 unique paths) match. The two unavailable supplementary outputs are all16-n8-hhalf.json and quick-n6.json. The duplicate summary.json entry is preserved; SHA256SUMS.recovered.txt records the 17 recovered unique paths.
- Reconstructed the exact Phase-IV/V/VI regression tree and independently reran python3 -m unittest discover -s tests -v: 20/20 passed.
- The replay used ChatGPT Linux, AMD EPYC 9V74 (5 visible vCPUs), Python 3.13.5, NumPy 2.3.5, and SciPy 1.17.0. It was a regression-test replay only; no scientific numerical integration or Hamiltonian evolution was rerun.
- The earlier Git-content mismatch audit is superseded for the recovered Phase-VI files: the original Library bytes have been restored and the Git blob identities now match the local original files. The two missing supplementary outputs remain explicitly pending.

## 2026-12-05 — Phase VI-A exact-byte integration and independent test replay

- Restored the original Phase-VI-A sources, tests, environment, matched K/Fock results, run manifest, summary, test output, and theory note from the Library snapshot.
- Preserved the exact historical STATUS.md, RESEARCH_LOG.md, and Phase-IV reference source under provenance/phase6a-original-snapshot; current main-branch documents and src/sd_residual.py remain unchanged.
- The original final checksum list has 28 lines and 27 unique paths. The repeated run-manifest entry is retained. K4-N5-exploratory and K4-N5-matched-loose are byte-identical and share one Git blob; the original checksum list records both names.
- Added a recovered checksum list with 27 unique paths and explicit path mappings for the three historical snapshot files. All original SHA-256 values match.
- Replayed python3 tests/test_phase6_extended_scan.py -v from the exact recovered Phase-VI-A source/data: 6/6 passed. This was a regression-test replay only; no scientific numerical integration or Hamiltonian evolution was rerun.
- The matched K=1..4 scan remains nonmonotonic. K=3 Fock/time refinement is validated at the recorded settings; K=4 Nmax=5 SD residual is not time-stencil converged and K=4 Nmax=6 remains pending.

## 2026-12-05 — Phase VII existing-source reconciliation

- Found an existing validation/ctp-autonomous-research branch containing phase7-reconciled source files, N6 acceptance data, and N7 archive-audit data.
- The branch reconciliation record states that all three optimized Phase-VII source modules match the original archive and the source hashes in PR #8.
- The reconciliation record identifies a test-file SHA mismatch between the recovered archive and PR #8's source manifest. The two versions remain separately tracked until exact test bytes are restored.
- No Phase-VII calculation was rerun. PR #8 remains Draft pending the exact test-file and complete native-output archive reconciliation.

## 2026-12-05 — Phase VII source byte verification and dependency reconciliation

- Fetched the three optimized source modules from the PR #8 branch as Base64 and independently computed SHA-256 from the decoded file bytes. All three match the original Phase-VII source manifest and the corresponding Git Blob SHA-1 values:
  - `src/phase7_fast_ops.py`: 4,397 bytes; SHA-256 `0daf7573ae92d7f16db3f50ae6f6720c4ed399a870eaaa9b6a37c9a6307bb4c8`; Git Blob SHA-1 `7e96aa96e33d4a0c60061d56fa19ac6b2a68e04b`.
  - `src/phase7_forward_batched.py`: 6,957 bytes; SHA-256 `c97a228745da7613ef95b5c6f585dd7f4d3fb29fb1161c9c0ee9c2b7e2ab558d`; Git Blob SHA-1 `8a3ca103e9e112a0bac309ba0f89f26f3b9bb55e`.
  - `src/phase7_batched_ctp.py`: 9,208 bytes; SHA-256 `556131a16e55d1af80d3e2b9b345d50a84c910a97133c6c594df21b83409ee91`; Git Blob SHA-1 `b8946995f38351ca21cc297af1af8a65eb120894`.
- The same three Git Blob SHA-1 values are present on `validation/ctp-autonomous-research`; the source files are byte-identical across the two branches. Source recovery is complete and requires no rewrite.
- PR #6 is merged to main at `ea90774d5866150c22545a96f2e2c90f9d90863e`; PR #7 is merged to main at `66aa27f31e824348198a7abe58c340c15a23f0a7`. PR #8 correctly targets current main and remains Draft.
- The Library contains `/探索新研究方向/phase7-cutoff-scan-001.tar.xz` (31,672 bytes). Raw-byte materialization was attempted and explicitly denied because this Project file has no authorized raw-byte materialization path. No matching duplicate was found in the connected Google Drive. The recorded archive SHA-256 remains `e8e720bcb253ddd9bfd657e42a0902226a5a2dbb07a81c3b39560f1bd78a8b87`; it was not recomputed from raw bytes in this session.
- The exact archived `tests/test_phase7.py` is absent from both the PR #8 branch and the autonomous-research branch; Git history for that path also contains no commit. The PR source manifest records `06243d6d1df12efc970aa07391104621aa0c8c1b09e3cd45f7acb7b00035af20`, while the existing archive reconciliation record identifies the archived test as `3dffa0f668dc400b4fc76b39423c8d5f25773346b6a926db47dfc2059d02690c`. These remain distinct until the exact archived test bytes are restored.
- Reused, without rerunning, the existing downstream evidence: the N6 CF4 verification record reports PASS; at CF4 dt=0.05 its maximum relative differences against independent DOP853 are 3.42e-8 for F4c and 3.40e-10 for the connected source, with a maximum relative difference 2.18e-7 across the seven signed primitive moments. The N7 audit remains archival and explicitly lacks independent 16-branch seven-moment data and a full N7 CF4 all-branch three-stencil/single-vector bridge.
- No Phase-VII scientific propagation or numerical integration was rerun. PR #8 remains Draft pending exact test-file identity and complete original native-output/run-manifest/checksum reconciliation.


## 2026-12-05 — Phase VII original archive committed and round-trip verified

- Added the original 31,672-byte `phase7-cutoff-scan-001.tar.xz` to PR #8's Git tree as five contiguous byte-preserving Git blobs, with a machine-readable archive manifest and reassembly instructions.
- Fetched all five blobs back from GitHub. Each chunk's byte length, raw SHA-256 and Git Blob SHA-1 matched the local original.
- Reassembled the fetched chunks: 31,672 bytes; SHA-256 `e8e720bcb253ddd9bfd657e42a0902226a5a2dbb07a81c3b39560f1bd78a8b87`, exact match to the uploaded original archive.
- The archive contains 31 regular files and 32 TAR entries. Its source manifest passes 9/9 hashes and its native-output checksum list passes 20/20 hashes.
- The exact archived `tests/test_phase7.py` is 6,593 bytes and hashes to `3dffa0f668dc400b4fc76b39423c8d5f25773346b6a926db47dfc2059d02690c`. This is the authoritative archived test identity; the different `06243d6d...` value belongs to the earlier PR-side provenance manifest.
- No Phase-VII numerical propagation, Hamiltonian evolution, or scientific integration was rerun.
- PR #8 now contains the complete original archive and the three independently verified source modules in its Git tree. The archive-recovery task is complete; remaining work is PR review/merge and separate downstream scientific tasks.


## 2026-12-05 — Phase VII PR #8 merged to main

- PR #8 merged to main at `d30ea311b1eaba5eb76060f675c15290a427577e`.
- The five original archive chunks, archive manifest and reassembly instructions are now part of main.
- GitHub round-trip verification passed for all five chunks; reassembly reproduced the original 31,672-byte archive and SHA-256 `e8e720bcb253ddd9bfd657e42a0902226a5a2dbb07a81c3b39560f1bd78a8b87`.
- The original archive's source manifest passes 9/9 and native-output checksum manifest passes 20/20. The exact archived test identity is `3dffa0f...`; the original test log records 13/13.
- PR #8 integration did not rerun Phase-VII numerical propagation, Hamiltonian evolution or scientific integration.
- Phase VII archive recovery is closed. The separate N6 CF4/Chebyshev and N7 audit remain downstream scientific validation records; higher-cutoff and continuum tasks remain open.
