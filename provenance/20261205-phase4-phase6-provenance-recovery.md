# Research Task Brief — Phase IV–VI Historical Provenance Recovery

**Task ID:** 20261205-phase4-phase6-provenance-recovery  
**Status:** recovery evidence collected; repository archive integration pending  
**Prepared on:** 2026-12-05  
**Prepared by:** ChatGPT  
**Assigned to:** ChatGPT  
**Research topic:** Non-Gaussian multiparticle production; historical numerical archive integrity  
**Baseline repository:** `lm846802297-bit/non-gaussian-multiparticle-production`  
**Baseline branch and commit:** `main` @ `4d78c9f269a4e9fb9a7f7e359f688198a5cac377`  
**Related PRs:** [#5](https://github.com/lm846802297-bit/non-gaussian-multiparticle-production/pull/5), [#6](https://github.com/lm846802297-bit/non-gaussian-multiparticle-production/pull/6), [#7](https://github.com/lm846802297-bit/non-gaussian-multiparticle-production/pull/7), and [#14](https://github.com/lm846802297-bit/non-gaussian-multiparticle-production/pull/14)

---

## 1. Research question

Recover the exact execution-time source, test, environment, configuration, native-output, run-manifest, and checksum bytes for the historical Phase IV, Phase V, Phase VI, and Phase VI-A runs. Determine which run bundles can be verified directly from the original ChatGPT Library snapshots and which require a new source-pinned run.

**Included**
- Phase-IV early composite-source diagnostic: `phase4-ctp-sd-residual-001`.
- Phase-IV high-precision all-forward SD run: `phase4-sd-001`.
- Phase-IV/V multi-configuration runs, including `phase4-multiconfig-001` and `phase5-multiconfig-sd-001`.
- Phase-VI all-16-CTP and K=1,2,3 scan: `phase6-ctp-sd-001`.
- Phase-VI-A K=1..4 and Fock/stencil extension: `phase6-kcut-extension-001`.

**Excluded**
- New physics derivations, new continuum claims, and new parameter scans.
- Phase VII implementation/archive completion (tracked separately in PR #8).
- Rewriting historical numerical values, old hashes, or pre-adoption run manifests.

**Intended claim:** byte-level recovery status for each historical run bundle, with a clear separation between recovered computational provenance, incomplete dependency closure, and unrecovered documentation snapshots.

## 2. Primary sources, files, and repositories

| Type | Exact source and version | Relevant paths / identifiers | Provenance |
|---|---|---|---|
| Project instructions | Baseline `main` | `AGENTS.md`, `README.md`, `STATUS.md`, `research/standards-lock.yaml`, `provenance/README.md` | Baseline commit above |
| Phase-IV run | `phase4-sd-001` | `src/sd_residual.py`, `tests/test_sd_residual.py`, `provenance/phase4-environment.txt`, `results/phase4-sd-001/*` | Library source/test/env/run-manifest/checksum file IDs: `file_000000005b248230966ecfa87c478f08`, `file_0000000028808230b1a29ef3b972d409`, `file_000000000c5c82308a172532f34fe828`, `file_00000000b6888230876618aeb076d832`, `file_00000000f5e08230ba3e37c7a2f5e3db` |
| Phase-VI run | `phase6-ctp-sd-001` | `src/ctp_sd_all_branches.py`, `tests/test_ctp_sd_all_branches.py`, `provenance/phase6-environment.txt`, `results/phase6-ctp-sd-001/*`, `results/phase6-kcut-scan-001/*` | Library source/test/env/run-manifest/checksum file IDs: `file_0000000032c481f59c039995e7c55364`, `file_00000000168c82308a104122e2512cd9`, `file_00000000f634823097d60b8bcd173069`, `file_00000000d6e48230aa10ea20778228d4`, `file_000000002e348230bde42b76755df4b8` |
| Phase-VI-A run | `phase6-kcut-extension-001` | `src/sd_residual_cached.py`, `src/build_phase6_manifest.py`, `tests/test_phase6_extended_scan.py`, `provenance/phase6-extension-environment.txt`, `results/phase6-kcut-extension-001/*` | Library snapshots identified in the 2026-11-22 Library inventory; exact file IDs and hashes to be recorded in the recovery log |
| Git history | PR #5–#7 and their branches | Original implementation commits, merge bases, branch heads, and raw Git blobs | GitHub REST commit/PR records |
| Adopted standards | Central commit `14155487afc075d301fa7f6cf452c7bff137e869` | Task Handoff, Research Quality Gate, Research Compute Policy, Calculation-result Archival Policy, RCRPS v1.0.1, Git Merge Policy | Pinned central standards |

Unavailable sources and impact: the original Phase-IV theory-note snapshot referenced by SHA-256 `ee99bf6e3fd32c9229f7493826bf2368f732bae1b7fcd37ef5765f0822488c47` has not yet been located. Phase-VI's historical manifest does not explicitly fingerprint its imported `src/sd_residual.py` dependency; this dependency must be recorded in a separate recovery supplement using the exact recovered Phase-IV source fingerprint.

## 3. Git baseline and versions

- Repository: `lm846802297-bit/non-gaussian-multiparticle-production`
- Baseline branch: `main`
- Baseline commit: `4d78c9f269a4e9fb9a7f7e359f688198a5cac377`
- Historical implementation commit for Phase-IV source: `2a8c6f12842d3ebe53b813130cad9798478c1744`
- Phase-VI PR #6 head: `bbad28cd616b39afeac941200e777e06e76879d8`
- Phase-VI-A PR #7 head: `18ce8df95d3a797615feab9236262bcc20f4ed35`
- Working branch: `recovery/phase4-phase6-provenance-20261205`
- Inputs/configurations: run-local JSON configuration files and the parameters recorded in each original manifest.
- Working-tree state: a new named recovery branch; no direct changes to `main`.

## 3A. Central standards provenance

- Central repository: `lm846802297-bit/high-energy-theory-research`
- Exact central source commit: `14155487afc075d301fa7f6cf452c7bff137e869`
- Standards lock path: `research/standards-lock.yaml`
- Standards lock SHA-256: `087904f8eaf0d25cf5e0605d6a73dbda03284f1bf0d9cad0e29b68c880a5d3a8`
- Applied profiles: `core-governance`, `research-compute`, `task-handoff`, `scientific-diff`, `research-quality-gate`, `calculation-result-archive`, `rcrps-v1.0.1`, `git-review-and-merge`.
- Project-local extensions: `AGENTS.md` (QFT/CTP and project scientific gates); `provenance/README.md` (immutable run-bundle rules).
- Task brief SHA-256: computed after this brief is committed.
- Machine-readable task provenance record: `research/standards-provenance/tasks/20261205-phase4-phase6-provenance-recovery.json`.

## 4. Conventions

This task is archival recovery, not a new physics calculation. Preserve the model and conventions already fixed in the historical records:
- Natural units `hbar = c = 1`.
- 1+1D real scalar `lambda(t) phi^4`, finite periodic volume `L=20`.
- The original normal-ordering prescription, momentum cutoff, Fock cutoff, pulse profile, event ordering, CTP branch assignment, and solver parameters remain those recorded in each run's original manifest.
- Distinguish all-forward, CTP-branch, free-vacuum, and K-cut scan outputs.
- Do not combine the early `lambda0=0.2` Phase-IV diagnostic with the later `lambda0=0.1` high-precision runs.

## 5. Assumptions and approximations

| Assumption / approximation | Reason and source | Validity range | Possible impact |
|---|---|---|---|
| Library raw files are candidate historical snapshots | Original file IDs, timestamps, byte sizes, and recorded SHA-256 values | Only after exact byte-hash verification | A file name or search snippet alone is not sufficient evidence |
| A one-byte newline difference is a serialization/commit issue | Compare raw Library bytes with Git blobs; verify using SHA-256 and Git blob identity | File-by-file | Never normalize bytes before hashing |
| Existing numerical outputs are reused when source and result fingerprints match | User's no-duplicate-computation rule and archival policy | Only for the exact recovered run | No new scientific result is inferred |
| Phase-VI dependency closure includes `src/sd_residual.py` | `ctp_sd_all_branches.py` imports `Correlator`, `pulse`, and `evolve` from it | Exact runtime source must be established | The old Phase-VI manifest did not record this dependency hash |

## 6. Known validated results

| Result / claim | Exact scope and benchmark | Evidence | Status |
|---|---|---|---|
| Phase-IV `phase4-sd-001` source/test/environment and representative raw output exist in the Library | `m=1,L=20,K=1,lambda0=0.1,T=1`, DOP853 | Original Library snapshots and recorded hashes | Recovery candidate; full file-by-file check pending |
| Phase-IV `phase4-ctp-sd-residual-001` source/test/result and environment snapshot exist | Early `lambda0=0.2` finite-projection diagnostic | Git branch history and Library environment snapshot | Recovery candidate; preserve as a separate historical run |
| Phase-VI source/test/environment/run manifest/checksum snapshots exist in the Library | All 16 CTP branches at K=1; all-forward K=1,2,3 scan | Original Library snapshots and recorded hashes | Recovery candidate; dependency closure and raw-file audit pending |
| Phase-VI-A source/test/environment/run-manifest/checksum snapshots exist in the Library | Matched K=1..4 scan and Fock/stencil refinements | Original Library inventory | Recovery candidate; raw-file and test-output audit pending |

## 7. Required independent derivation

N/A — no new physical derivation is authorized by this task. Existing theory and numerical results are preserved. Any newly discovered physics or implementation discrepancy must be recorded separately and must not be hidden inside a provenance-only change.

## 8. Required numerical and technical checks

| Check | Method / independent implementation | Acceptance criterion |
|---|---|---|
| Original file identity | SHA-256 on raw Library materializations; compare with run manifest and `SHA256SUMS.txt` | Exact 64-hex match |
| Git object identity | Compare exact restored bytes with Git blob identity | GitHub blob SHA-1 matches restored raw bytes |
| Source/test identity | Verify entry point, tests, and imported local modules | All executed local source dependencies are fingerprinted |
| Environment identity | Hash original environment file; inspect runtime/hardware/dependency fields | Exact original hash and complete recorded environment |
| Native output integrity | Hash every original raw JSON/text output | Exact match; no numerical values rewritten |
| Manifest integrity | Verify run-manifest hash in external checksum list | Exact match; preserve original manifest bytes |
| Checksum completeness | Compare manifest entries with checksum paths and actual files | No unexplained missing entries; duplicate paths explicitly classified |
| Test-log identity | Hash original test-output log and compare with the source/test snapshot | Exact match; a historical log is not presented as a fresh rerun |
| Dependency closure | Inspect imports and map each dependency to its execution-time source fingerprint | Every dependency either recovered or explicitly marked unresolved |
| Recalculation decision | Compare recovered source, inputs, environment, and outputs | Reuse exact historical run; create a new immutable run only if a required artifact cannot be recovered |

No numerical recalculation is part of the initial acceptance target.

## 9. Expected outputs

| Deliverable | Required path / format | Acceptance condition |
|---|---|---|
| Task brief | `provenance/20261205-phase4-phase6-provenance-recovery.md` | Complete and hash-bound |
| Task standards provenance | `research/standards-provenance/tasks/20261205-phase4-phase6-provenance-recovery.json` | Valid against the pinned central schema |
| Recovery evidence | `provenance/PHASE4_PHASE6_INTEGRITY_AUDIT_2026-12-05.md` plus a dated recovery supplement | Exact hashes and missing artifacts classified |
| Original run bundles | Existing `results/<run_id>/` paths | Original raw outputs and historical manifests preserved |
| Dependency supplement | `provenance/phase6-dependency-provenance.json` | Exact Phase-VI imported-module source identity and provenance |
| PR | Focused recovery PR from the named branch | Exact base/head, file inventory, hashes, and review disposition |

Reproduction commands: `sha256sum -c SHA256SUMS.txt` from the run-bundle root, plus the central standards-adoption validator for the task brief/provenance record. Historical test logs remain historical; any fresh test execution is recorded separately with its actual environment.

**Required conclusion level:** archival-integrity verified per run bundle; scientific validity remains at the scope of the original run and its original validation evidence.

## 10. Unresolved questions

| Open question | Impact | Blocking? | Next discriminating check |
|---|---|---|---|
| Original Phase-IV theory-note bytes matching `ee99bf6e...` | One documentation entry in the original manifest | Blocks a full original checksum pass, not the numerical source/output linkage | Search Library and Git history; preserve the mismatch if unrecoverable |
| Exact Phase-VI imported `src/sd_residual.py` dependency at execution time | Dependency closure of all-CTP run | Yes for full dependency-complete provenance | Match the recovered source to the Phase-IV run fingerprint and commit chronology |
| Phase-VI `all16-n8-hhalf.json` and `quick-n6.json` Library snapshots | Two raw-output entries | Yes for full Phase-VI bundle integrity | Locate and hash exact raw files; do not recreate from summaries |
| Phase-VI-A test-output and raw-result snapshots | Test-output checksum and several result entries | Yes for full Phase-VI-A bundle integrity | Locate Library originals and verify every manifest entry |

---

## 11. Recovery results

The original Library snapshots have now been materialized and byte-hashed. See [PHASE4_PHASE6_RECOVERY_RESULTS_2026-12-05.md](PHASE4_PHASE6_RECOVERY_RESULTS_2026-12-05.md) for the complete per-file record.

- Phase-IV initial composite-source diagnostic: 21/25 checksum entries match. Exact source, tests, environment, manifest, configuration, raw outputs, logs, and theory notes are recovered; four generated `.pyc` cache files are absent.
- Phase-IV high-precision run: 19/20 checksum entries match; source, tests, environment, manifest, configuration, numerical outputs, logs, and plotting artifacts are exact. One historical theory-note snapshot remains missing.
- Phase-IV multi-configuration run: 12/13 checksum entries match; source, tests, environment, manifest, and all four configurations/refinements are exact. One historical theory-note revision remains unresolved.
- Phase-V multi-configuration run: all 18 checksum entries match, including exact source, tests, environment, manifest, theory note, status/log records, and native outputs.
- Phase-VI all-CTP run: 18 checksum entries match; exact source, tests, environment, manifest, imported Phase-IV dependency, test log, primary CTP outputs, and K-cut scan outputs are recovered. Two supplementary raw outputs remain unlocated; the checksum list repeats the summary path.
- Phase-VI-A K/Fock extension: all 28 final checksum entries match; source, cached engine, builder, tests, environment, run manifest, native outputs, summary, and final test log are recovered. The final checksum file has a duplicate run-manifest entry. The earlier empty-file test-output checksum is a superseded preliminary variant.

No recalculation is required for recovered computational bundles. Historical source and raw outputs are preserved unchanged. The remaining work is to locate the two supplementary Phase-VI outputs and the two exact theory-note revisions, then commit the recovered snapshots to a dedicated immutable archive path.

## Execution instructions

- Preserve original Library snapshots and historical run files.
- Never replace a recorded hash with the hash of a different file revision.
- Do not rerun calculations whose exact source, inputs, environment, and native outputs are recovered.
- If a required snapshot cannot be recovered, create a new immutable run ID and record its actual source commit, complete dependency hashes, inputs, environment, hardware, parameters, native outputs, tests, convergence checks, and independent physical validation.
- Do not merge PR #6 or #7 until their applicable source-to-result and dependency-provenance gates are closed.


## Git archive integration status

The original Library raw-file snapshots are verified and preserved. A trial GitHub write using the Files text-read projection failed post-write SHA-256 verification; those text-projected copies were excluded from this clean branch. The clean recovery PR contains only task metadata and audit documentation, not a claim that raw snapshots have been copied into Git. A byte-preserving transfer path must pass post-upload hash verification before any recovered bundle is accepted as Git-archived.
