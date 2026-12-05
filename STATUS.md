# Research Status

Last updated: 2026-12-05

## Current phase

Phase IV–VI raw snapshots are preserved in the byte-verified Git archive merged by PR #19. Phase VI core source, tests, original environment, run manifest, and primary outputs are integrated into main by PR #6 (merge commit `ea90774d5866150c22545a96f2e2c90f9d90863e`); two supplementary outputs remain unavailable. Phase VI-A is integrated by PR #7 (merge commit `66aa27f31e824348198a7abe58c340c15a23f0a7`) with exact-byte provenance and a separate 6/6 independent regression replay. PR #8 now contains the original 31-file, 31,672-byte Phase VII archive in five byte-preserving Git blobs. All five blobs were fetched back from GitHub, individually verified, and reassembled to the exact original archive SHA-256. The original source manifest passes 9/9 and native-output checksums pass 20/20. The archived test identity is `3dffa0f6...`; downstream N6/N7 records are reused; no completed scientific calculation is rerun.

## Completed

- Phase I: lowest-order Keldysh cut derivation and finite-volume perturbative benchmark.
- Phase II: exact two- and connected four-point Schwinger-Dyson hierarchy; finite-volume all-orders-in-projected-Hamiltonian dynamics; selected equal-time and unequal-time correlators.
- Phase III: all 16 CTP branch assignments for four selected spacetime configurations; Fock-cutoff convergence and CTP identities.
- Phase IV: projected normal-ordered six-field composite source and connected four-point SD residual for one reference configuration.
- Phase IV extension: repeated the all-forward SD residual at four noncoincident spacetime configurations, checked spatial translation invariance, and refined time stencil and Fock cutoff.

## Phase IV multi-configuration results — original Library provenance recovered

Parameters: m=1, L=20, Kcut=1, lambda0=0.1, T=1, Nmax=8, h=0.003125, a=0.1; DOP853 with rtol=2e-9 and atol=2e-11.

- Archived A reference value: relative SD residual 6.12712e-6.
- Archived B spatial-translation value: 6.13134e-6.
- Archived C changed-time-separation value: 6.10741e-6.
- Archived D earlier-pulse value: 5.37600e-6.
- Translation invariance: relative differences in F4c, M33, and connected source below 2.1e-13.
- Halving h from 0.003125 to 0.0015625 reduces the reference residual to 1.89285e-6.
- Increasing Nmax from 8 to 10 changes F4c, M33, and source by less than 3e-9 relative.
- The original test-source SHA-256 and run manifest match the recovered Library snapshots; the original test log reports five multi-configuration tests passed.

## Provenance recovery status — 2026-12-05

The original Library raw-file snapshots have now been recovered and checked against the historical run manifests and SHA-256 lists:

| Run | Verified archive status | Remaining item |
|---|---|---|
| Phase-IV initial composite-source diagnostic | 21/25 checksum entries match; all computational source, test, environment, manifest, configuration and native outputs match | Four generated Python bytecode cache files |
| Phase-IV high-precision SD | 19/20 entries match; all computational inputs and numerical outputs match | One theory-note revision |
| Phase-IV multi-configuration SD | 12/13 entries match; all computational inputs and numerical outputs match | One theory-note revision |
| Phase-V multi-configuration SD | 18/18 entries match | None |
| Phase-VI all-16-CTP | Source, tests, environment, manifest, Phase-IV dependency, test log and primary outputs match | Two supplementary raw outputs: `all16-n8-hhalf.json`, `quick-n6.json` |
| Phase-VI-A K/Fock extension | All 28 final checksum entries match | Duplicate run-manifest entry in final checksum list |

The earlier Git-blob mismatch audit correctly identified that current main-branch files differed from the original execution snapshots. The original snapshots are now recovered in Library and their hashes verified. See [Phase IV–VI recovery results](provenance/PHASE4_PHASE6_RECOVERY_RESULTS_2026-12-05.md).

**Phase IV–VI Git archive integration is complete.** PR #19 merged the five byte-preserving archive chunks and manifest into main. All five chunks were fetched back from GitHub and matched their recorded byte lengths, raw SHA-256 values, and Git Blob SHA-1 values. Reassembly reproduced the 66,648-byte canonical archive with SHA-256 `16c5fc0dcb439b7e367036796cd98f9925f027856ec4c5d385ab8e075aa40271`; byte comparison and XZ integrity checks passed. Nine unique historical paths remain unavailable and are listed in the recovery record. No original checksums or numerical results were changed.

PR #6 is merged to main (merge commit `ea90774d5866150c22545a96f2e2c90f9d90863e`). PR #7 is merged to main (merge commit `66aa27f31e824348198a7abe58c340c15a23f0a7`). PR #8 remains Draft; its source modules are restored, but the exact archived test file, native per-run outputs, and original checksum manifest still require reconciliation.

## Phase VI — all-16 CTP and momentum-cutoff results

- Configuration A: all 16 CTP components; maximum relative SD residual is 6.12712e-6 at Nmax=8 and 6.08935e-6 at Nmax=10.
- Configuration C: all 16 CTP components; maximum relative SD residual is 6.29661e-6 at Nmax=8.
- Largest-time identity residual of F4,c: 3.78e-17 absolute.
- Complement-branch conjugation residual: zero at stored floating-point precision.
- Nmax=8 to 10 maximum relative changes across branches: 1.56e-8 for F4,c, 1.67e-9 for M33, and 1.66e-9 for the composite source.
- Free-vacuum F4,c is below 2e-17; maximum absolute SD residual is below 2.7e-12.
- The all-forward K=1,2,3 scan is strongly nonmonotonic. It remains a finite-regulator result.

## Phase VI exact-byte restoration and independent replay — 2026-12-05

- Restored 18 original files to the Phase-VI branch: 17 unique computational files plus the original checksum list. These files are now integrated into main via PR #6, merge commit `ea90774d5866150c22545a96f2e2c90f9d90863e`.
- Original checksum list: 18/20 entries match; 17/19 unique paths are recovered. The two unavailable supplementary files are all16-n8-hhalf.json and quick-n6.json; the duplicate summary.json checksum line is preserved.
- Added SHA256SUMS.recovered.txt for the 17 recovered unique run files. Original checksums were not rewritten.
- All 18 restored Git blob IDs match the local git hash-object values.
- Replayed the combined Phase-IV/V/VI regression suite from the exact recovered source and data: 20/20 tests passed in ChatGPT Linux. This replay performed no Hamiltonian evolution or numerical integration.
- The original run environment remains the Intel Xeon Platinum 8573C snapshot. The independent replay environment (AMD EPYC 9V74, Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0) is separately recorded.
## Phase VI-A — extended K and Fock-cutoff study

- Matched all-forward scan at common Nmax=5, K=1..4: the sequence is nonmonotonic. The K=4 values are |F4c|=3.92867110e-5 and |S4c|=2.88171695e-3.
- K=3 Fock refinement Nmax=5 to 6 changes |F4c| by 0.1269%, |M33| by 0.00256%, and |S4c| by 0.00256%. Halving h from 0.00625 to 0.003125 lowers the relative SD residual from 2.65531e-5 to 7.15760e-6.
- K=4 Fock refinement Nmax=4 to 5 changes |F4c| by 0.4333%, |M33| by 0.1380%, and |S4c| by 0.1379%. The Nmax=4 residual is about 2.70e-3; Nmax=5 lowers it to about 1.30e-5.
- At K=4, Nmax=5, the h-refinement residual changes from 1.30105e-5 to 1.40361e-5. The SD residual remains time-stencil unconverged. K=4, Nmax=6 remains pending.
- Six Phase-VI-A tests pass. The prefix-cache engine reproduces the original stored K=1, Nmax=5 observables exactly.

## Phase VI-A exact-byte integration and independent replay — 2026-12-05

- Preserved the 27 unique original checksum paths from the Phase-VI-A final manifest. The two identical K4-N5 JSON aliases share one exact Git blob; the repeated run-manifest checksum line remains in the original final manifest. The full Phase VI-A snapshot and provenance are now integrated into main via PR #7, merge commit `66aa27f31e824348198a7abe58c340c15a23f0a7`.
- Preserved the exact original Phase-VI-A STATUS, RESEARCH_LOG, and Phase-IV reference source under provenance/phase6a-original-snapshot, so the current main-branch status/log and current src/sd_residual.py remain unchanged.
- The recovered checksum list maps those three historical snapshots to their provenance paths and verifies all 27 unique original file hashes.
- Replayed the Phase-VI-A regression suite from the exact recovered sources and data: 6/6 tests passed in ChatGPT Linux. No Hamiltonian evolution or scientific integration was rerun.
- The original run environment (Intel Xeon Platinum 8573C, Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0) and the independent replay environment (AMD EPYC 9V74, Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0) are recorded separately.
## Phase VII provenance reconciliation — 2026-12-05

- PR #8 retains the matched K=1..5 finite-cutoff scan and K=3 all-16 CTP validation through Nmax=7.
- A separate validation/ctp-autonomous-research branch contains the Phase-VII reconciled source set, N6 acceptance records, and N7 archive-audit records.
- The three optimized source modules are present in PR #8 and their Git Blob SHA-1 values exactly match the corresponding files in `validation/ctp-autonomous-research`.
- `tests/test_phase7.py` is absent from both the PR #8 branch and the separate reconciliation branch. PR #8's source manifest records SHA-256 `06243d6d1df12efc970aa07391104621aa0c8c1b09e3cd45f7acb7b00035af20`; the existing archive reconciliation record identifies the archived test as `3dffa0f668dc400b4fc76b39423c8d5f25773346b6a926db47dfc2059d02690c`. Preserve these as distinct identities until the exact archived test is restored.
- The original `phase7-cutoff-scan-001.tar.xz` is recorded as 31,672 bytes with expected SHA-256 `e8e720bcb253ddd9bfd657e42a0902226a5a2dbb07a81c3b39560f1bd78a8b87`; it is located at `/探索新研究方向/phase7-cutoff-scan-001.tar.xz`. The Library Project-file storage does not expose an authorized raw-byte materialization path in this runtime, so the archive digest has not been independently recomputed here.
- The separate `validation/ctp-autonomous-research` branch contains Stage 01 K=5 N=6/N=7 DOP853 records, independent source checks, N6 CF4/Chebyshev acceptance, and an N7 archival audit. These are separate downstream results and acceptance gates. Reuse them; do not repeat completed calculations or fold them into PR #8's original scientific claims.

## Remaining work

- Retain the explicit missing-file disposition for the two supplementary Phase-VI outputs (`all16-n8-hhalf.json` and `quick-n6.json`); they are not required by the 20-test regression suite.
- Recover the exact historical theory-note revisions for the two Phase-IV run manifests; generated `.pyc` files are nonessential derived artifacts.
- Transfer the verified Phase-VII archive contents (exact test, 20 checksum-verified native outputs, run manifest, and checksum manifest) into the PR #8 Git tree, fetch them back, and verify their hashes. The original archive hash and all local manifest checks now pass.
- Repeat the six-field source and SD-residual test for additional CTP contour assignments.
- Increase momentum-mode cutoff and assess Kcut convergence; current Phase-IV calculations use Kcut=1.
- Extend from selected configurations to a structured four-coordinate spacetime grid.
- Derive and compare controlled six-point closures (2PI/Bethe-Salpeter versus 4PI) against the finite-Hilbert reference.
- Complete continuum and infinite-volume extrapolations before making continuum-QFT claims.

## Scientific status

The Phase-IV/V/VI raw archive is byte-verified in main. Phase VI core and Phase VI-A provenance are integrated into main through PR #6 and PR #7; two supplementary Phase-VI outputs remain unavailable. The Phase-VI momentum-mode scan remains unconverged. PR #8 contains the three reconciled Phase-VII source modules and the original 31-file archive in five byte-preserving Git blobs; GitHub readback and reassembly SHA-256 checks pass. The separate `validation/ctp-autonomous-research` branch preserves downstream K=5 N=6/N=7 records and audits. Continuum and infinite-volume extrapolations and controlled 2PI/4PI closure comparisons remain open.