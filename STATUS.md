# Research Status

Last updated: 2026-12-05

## Current phase

Phase IV–VI raw snapshots are now preserved in the byte-verified Git archive merged to main by PR #19. Phase VI's exact source, tests, original environment, run manifest, and primary outputs are restored in the Phase-VI integration branch; two supplementary outputs remain unavailable. Phase VI-A's original snapshot is now integrated with exact-byte provenance and a separate 6/6 regression replay. Phase VII's source/test/native-output archive remains incomplete. No recovered scientific calculation requires rerunning.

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

**Git archive integration remains pending.** A trial write through the Files text-read projection failed post-write SHA-256 verification. The text-projected copies were excluded from the clean recovery PR. The original Library raw files remain the canonical recovered bytes. Do not replace historical hashes or claim those files have been copied byte-exactly into Git.

PR #6 remains Draft pending the two supplementary Phase-VI outputs or an explicit disposition. PR #7's own Phase-VI-A computational provenance is recovered but it remains stacked on PR #6. PR #8 remains Draft until its referenced source files, tests, native outputs, run manifest and checksum list are archived.

## Phase VI — all-16 CTP and momentum-cutoff results

- Configuration A: all 16 CTP components; maximum relative SD residual is 6.12712e-6 at Nmax=8 and 6.08935e-6 at Nmax=10.
- Configuration C: all 16 CTP components; maximum relative SD residual is 6.29661e-6 at Nmax=8.
- Largest-time identity residual of F4,c: 3.78e-17 absolute.
- Complement-branch conjugation residual: zero at stored floating-point precision.
- Nmax=8 to 10 maximum relative changes across branches: 1.56e-8 for F4,c, 1.67e-9 for M33, and 1.66e-9 for the composite source.
- Free-vacuum F4,c is below 2e-17; maximum absolute SD residual is below 2.7e-12.
- The all-forward K=1,2,3 scan is strongly nonmonotonic. It remains a finite-regulator result.

## Phase VI exact-byte restoration and independent replay — 2026-12-05

- Restored 18 original files to the Phase-VI branch: 17 unique computational files plus the original checksum list.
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

- Preserved the 27 unique original checksum paths from the Phase-VI-A final manifest. The two identical K4-N5 JSON aliases share one exact Git blob; the repeated run-manifest checksum line remains in the original final manifest.
- Preserved the exact original Phase-VI-A STATUS, RESEARCH_LOG, and Phase-IV reference source under provenance/phase6a-original-snapshot, so the current main-branch status/log and current src/sd_residual.py remain unchanged.
- The recovered checksum list maps those three historical snapshots to their provenance paths and verifies all 27 unique original file hashes.
- Replayed the Phase-VI-A regression suite from the exact recovered sources and data: 6/6 tests passed in ChatGPT Linux. No Hamiltonian evolution or scientific integration was rerun.
- The original run environment (Intel Xeon Platinum 8573C, Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0) and the independent replay environment (AMD EPYC 9V74, Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0) are recorded separately.
## Phase VII provenance reconciliation — 2026-12-05

- PR #8 retains the matched K=1..5 finite-cutoff scan and K=3 all-16 CTP validation through Nmax=7.
- A separate validation/ctp-autonomous-research branch contains the Phase-VII reconciled source set, N6 acceptance records, and N7 archive-audit records.
- The three optimized source modules are identified by the reconciliation record as matching the original archive and PR #8 source manifest.
- The archive test file and the test SHA recorded in PR #8's source manifest differ. Keep the two test versions distinct until the exact archived test is restored.
- PR #8 remains Draft until the test provenance discrepancy and complete native-output archive are reconciled. Reuse the existing N6/N7 results; do not repeat completed calculations.

## Remaining work

- Locate the two supplementary Phase-VI outputs or retain their explicit missing-file disposition; they are not required by the 20-test regression suite.
- Locate the two supplementary Phase-VI files or document their disposition without rerunning the core calculation.
- Recover the exact historical theory-note revisions for the two Phase-IV run manifests; generated `.pyc` files are nonessential derived artifacts.
- Complete the Phase-VII source, test, native-output, run-manifest, and checksum archive before merging PR #8.
- Repeat the six-field source and SD-residual test for additional CTP contour assignments.
- Increase momentum-mode cutoff and assess Kcut convergence; current Phase-IV calculations use Kcut=1.
- Extend from selected configurations to a structured four-coordinate spacetime grid.
- Derive and compare controlled six-point closures (2PI/Bethe-Salpeter versus 4PI) against the finite-Hilbert reference.
- Complete continuum and infinite-volume extrapolations before making continuum-QFT claims.

## Scientific status

The Phase-IV/V/VI raw archive is byte-verified in main. The Phase-VI core source/test/environment/manifest and 17 unique raw files are restored byte-exactly in the integration branch; two supplementary outputs remain unlocated. The Phase-VI momentum-mode scan remains unconverged; Phase VI-A is integrated; the Phase-VII source/native-output archive remains open. Continuum and infinite-volume extrapolations and controlled 2PI/4PI closure comparisons remain open.