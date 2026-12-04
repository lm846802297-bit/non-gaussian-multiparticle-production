# Phase IV–VI Historical Provenance Recovery Results

**Recovery date:** 2026-12-05  
**Task:** `20261205-phase4-phase6-provenance-recovery`  
**Baseline:** `main` at `4d78c9f269a4e9fb9a7f7e359f688198a5cac377`  
**Method:** original Library raw-file snapshots were materialized into the ChatGPT Linux working container; SHA-256 was recomputed over the exact bytes and compared with each original run checksum list and run manifest. No line-ending normalization or reserialization was applied.

## 1. Phase-IV high-precision run — `phase4-sd-001`

### Exact execution inputs recovered

| File | Recovered SHA-256 | Original expected SHA-256 | Result |
|---|---|---|---|
| `src/sd_residual.py` | `dc338ca5b07d50cd1328f02d44eab4be9f0c5966b919ecae1fd8769c4faa0eda` | same | PASS |
| `tests/test_sd_residual.py` | `f884156f495a8df952218392fdab095d7e288507d4a9f2d5290f84deecb21a5b` | same | PASS |
| `provenance/phase4-environment.txt` | `4f601c5e9f55d3bb83c368d20c55742523b29c455691f61d0db58355e80b2cb9` | same | PASS |
| `results/phase4-sd-001/run-manifest.json` | `1f5f59210507b28fe484a842a8d1080725e445fa2a9b9ccdca1c009d8f4cdb17` | same | PASS |

The run manifest's own hash is present and matches the external `SHA256SUMS.txt` entry.

### Native outputs and presentation

The exact bytes of the configuration, free-vacuum result, primary result, Nmax=8/10 outputs, all time-stencil outputs, spatial-stencil outputs, summary, test log, plotting source, and two SVG masters were recovered. All 19 available entries in the original 20-line checksum list match exactly.

One original documentation snapshot remains unavailable:

- `theory/09-numerical-six-point-source-and-sd-residual.md`, expected SHA-256 `ee99bf6e3fd32c9229f7493826bf2368f732bae1b7fcd37ef5765f0822488c47`.

A related `theory-08.md` file was found, but its SHA-256 is `5c3b909c0921dc5a26a0a6bc50624a283846a7ddbb115a0b057602833a711d7c`; it is not the original file and is not substituted.

**Disposition:** computational provenance for the Phase-IV high-precision run is recovered. The only unresolved entry is a theory-note snapshot, not an executed source, test, environment, configuration, or native numerical output. No recalculation is required.

## 2. Phase-IV multi-configuration run — `phase4-multiconfig-001`

Recovered exact execution files:

| File | Recovered SHA-256 | Original expected SHA-256 | Result |
|---|---|---|---|
| `src/run_multiconfig_sd.py` | `cb56034111ebca1ddaa405ee089af210c1098e89c76e7da34f7aa4db3c9076d5` | same | PASS |
| `tests/test_multiconfig_sd.py` | `ef5a278bfba37309dc79a7a4184dc0ceedeb9dfb0621cc376b4823772ec1d186` | same | PASS |
| `provenance/phase4-multiconfig-environment.txt` | `fee0fa38e28415d8acb7218654c263a72e9293d629f352c5c20972400329dbef` | same | PASS |
| `results/phase4-multiconfig-001/run-manifest.json` | `dc760b4bb60971a62d87abaf8b984733dbe8c9d73dd2a605a59c64536b42c5d4` | same | PASS |

The four configurations A/B/C/D, A Nmax=10 refinement, A Nmax=8 finer-time-stencil result, and summary JSON were recovered. Their exact hashes match the final checksum list. The external list has 13 entries: 12 match, and one theory-document entry is unresolved.

The recovered Library theory document `theory/10-multi-configuration-sd-validation.md` has SHA-256 `0817ec2f4537e83b94ac8a0e6857bea7e21e1f65250d62547315a0d49077b0b7`, whereas the final run manifest/checksum list expects `e9d8a36d96964716e2d5ed3c865b1c6bb6ddfb57d1305e92ba2ecab57026edf5`. The recovered note is preserved as a related version, not represented as an exact match.

**Disposition:** computational provenance for the four-configuration run is recovered. The unresolved item is the exact theory-note revision only. No recalculation is required.

## 6. Phase VI all-16-CTP run — `phase6-ctp-sd-001`

### Exact execution files recovered

| File | Recovered SHA-256 | Original expected SHA-256 | Result |
|---|---|---|---|
| `src/ctp_sd_all_branches.py` | `bb7251f8ce111aec69d5ca4b8e5a5063d43296ea36b36c2240b99c4c7e9f489a` | same | PASS |
| `tests/test_ctp_sd_all_branches.py` | `bced0a5b809f6f32ed42e11e87513bf558e6e93ff885a3f0e1f17ebd85f24062` | same | PASS |
| `provenance/phase6-environment.txt` | `2d57c3f11facaf9f4225a076c62efea205f07e414244513b6191b6d9c5805a35` | same | PASS |
| `results/phase6-ctp-sd-001/run-manifest.json` | `0f8c8cdfd97e59424ccbdb4a03d17507d354a57fa079420f8fd555527a4f8f50` | same | PASS |
| `results/phase6-ctp-sd-001/test-output.txt` | `6a7a2bdb97326ed7e33f89e0baf070dcb857a61703510d8ffd847984120bf0a9` | same | PASS |

The imported `src/sd_residual.py` dependency is the exact Phase-IV execution-time source with SHA-256 `dc338ca5...`; this closes the dependency identity that the original Phase-VI manifest did not explicitly fingerprint.

The following native outputs were recovered and match their checksum entries: all16 Nmax=8 and Nmax=10, configuration-C all16 Nmax=8, free-vacuum all16, summary, and all seven K-cut scan files (K1-N5/N6, K2-N4/N5/N6, K3-N4/N5).

Two supplementary raw outputs referenced by the original checksum list were not present in the recovered Library staging folder:

- `results/phase6-ctp-sd-001/all16-n8-hhalf.json`, expected SHA-256 `522cb9f0089baf255bd22a444465edcabcd063c739af20442a8a8e5e65223b0d`.
- `results/phase6-ctp-sd-001/quick-n6.json`, expected SHA-256 `98f6d8f049b6a24aca27107cb20f0bf454d57a2e13fdfd9457379a69bd62709f`.

Result: 18 checksum entries match, 2 supplementary raw outputs remain unrecovered. The checksum file repeats `summary.json` once; both entries carry the same hash.

**Disposition:** exact source, test, environment, manifest, dependency, primary CTP outputs, K-scan outputs, and historical test log recovered. PR #6 remains Draft until the two supplementary outputs are located or formally classified as unavailable historical extras. No calculation is rerun.

## 7. Phase VI-A K/Fock extension — `phase6-kcut-extension-001`

### Exact execution files recovered

| File | Recovered SHA-256 | Original expected SHA-256 | Result |
|---|---|---|---|
| `src/sd_residual_cached.py` | `878a48bfb2ab59b38f493ceab8521738170908bc1e4bd534acf678e5aeed1052` | same | PASS |
| `src/build_phase6_manifest.py` | `b84461e65d50e01260288f8490fc3b8f8d44f3a99aa9b6a9588d45111dc7fb74` | same | PASS |
| `tests/test_phase6_extended_scan.py` | `499d6e55a202dbeb32a18b48c197a5695033550b73acdf2b8d5adfd517f4a33c` | same | PASS |
| `provenance/phase6-extension-environment.txt` | `2deab68bc4ef5128c9f2ea8835efecc3a3acffdeed747e18f5597ff8e82f59f9` | same | PASS |
| `results/phase6-kcut-extension-001/run-manifest.json` | `5273c2e27cfc9a5c2ee2df13029ba3b5dc2eafe0b2c62f4f30b2b44dc1ee73d1` | same | PASS |
| `results/phase6-kcut-extension-001/test-output.txt` (final Library snapshot) | `ce090ef4d0d085c9440a356c5c02d364968177555c9523d12ea5dfad3dc595a9` | final checksum list | PASS |

The final checksum list and final test-output snapshot match. The earlier checksum variant recorded the empty-file SHA-256 for `test-output.txt`; that is a stale preliminary checksum file. The final list retains a duplicate `run-manifest.json` entry.

All 28 checksum lines in the final list pass. The `K4-N5-exploratory.json` entry is byte-identical to the recovered `K4-N5-matched-loose.json` file: both have SHA-256 `9a05f1237feb381ec2357b213148be1ccea9611e2b76d884576b07a484e84d70`. The original exploratory filename can therefore be restored from the exact byte-identical snapshot without recalculation.

The reference dependency `src/sd_residual.py` matches the recovered Phase-IV source hash. The final environment, all K=1..4 native outputs, K=3 and K=4 Fock/time refinements, summary JSON/Markdown, test log, and source files are accounted for.

**Disposition:** Phase VI-A computational provenance is recovered. PR #7 remains stacked on PR #6; its own source-to-result archive can be marked recovered once the exact recovered snapshots are committed to the repository. No recalculation is required.

## 8. Consolidated recovery disposition

| Run bundle | Exact computational provenance | Remaining item | Recalculation |
|---|---|---|---|
| Phase-IV `phase4-sd-001` | Recovered | One theory-note revision | No |
| Phase-IV `phase4-multiconfig-001` | Recovered | One theory-note revision | No |
| Phase-VI `phase6-ctp-sd-001` | Recovered for source, tests, environment, dependency, test log and primary outputs | Two supplementary raw outputs | No, pending location search |
| Phase-VI-A `phase6-kcut-extension-001` | Recovered | Duplicate manifest entry in checksum list; final checksum version identified | No |

No historical numerical value, original hash, run manifest, or checksum file was rewritten. These findings are based on original Library snapshots and exact-byte SHA-256 checks in the ChatGPT Linux container. They are not fresh test executions or new scientific calculations.

## 9. Next actions

1. Search the Library and Git history for the two supplementary Phase-VI raw outputs and the exact Phase-IV multi-configuration theory-note revision.
2. Archive the recovered immutable source/test/environment/result snapshots under a dedicated repository recovery path with original relative paths and hashes; do not overwrite current main-branch code.
3. Add a Phase-VI dependency-provenance supplement explicitly fingerprinting the recovered `src/sd_residual.py`.
4. Update PR #6 and #7 descriptions with the recovered evidence. Keep PR #6 Draft until the two supplementary raw outputs are located or formally dispositioned; PR #7 remains dependent on PR #6.
5. Do not rerun Phase IV, Phase V, Phase VI, or Phase VI-A calculations whose exact computational bundles are recovered.


## 10. Git archive integration status

The raw Library files were materialized and verified in the ChatGPT Linux container. A subsequent attempt to write them into GitHub through the Files text-read projection was rejected during post-write integrity verification: the text-read content did not preserve the raw materialized bytes, and the resulting Git blobs matched later/current text projections rather than the recorded run-time SHA-256 values.

Those text-projected Git copies are excluded from the clean recovery branch and must not be merged. The original Library raw-file snapshots remain unchanged and are the canonical recovered bytes. The current recovery PR contains documentation, exact checksum evidence, task metadata, and a README describing this boundary; it does not claim that the raw bundles have been re-uploaded to GitHub.

The remaining Git archive task requires a byte-preserving transfer path. Any candidate transfer must be verified by recomputing SHA-256 from the Git blob after upload and matching the original checksum before it is accepted. No historical source, result, manifest, or checksum in main has been overwritten.
