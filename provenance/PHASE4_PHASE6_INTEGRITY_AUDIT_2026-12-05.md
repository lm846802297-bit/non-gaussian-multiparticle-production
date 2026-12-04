# Phase IV / Phase VI Provenance Integrity Audit

**Audit date:** 2026-12-05  
**Scope:** merged Phase-IV source/SD-result archives (PR #5) and the open Phase-VI all-CTP archive (PR #6).  
**Disposition:** historical numerical files preserved; source-to-result byte-level provenance is not verified.

## 1. Method

The SHA-256 values below were computed from the exact content of the committed Git blobs and compared with the values recorded in each run manifest and its external `SHA256SUMS.txt`.

The retrieved file content was checked against the Git blob object SHA-1 supplied by GitHub. The SHA-256 implementation was checked against standard SHA-256 test vectors. The comparisons therefore concern the current committed file bytes, not a rendered or reformatted preview.

## 2. Phase IV — merged PR #5

The Phase-IV run manifests and external checksum files agree with one another, but their recorded hashes do not match the current committed file contents.

### Phase-IV single-configuration run

| File | Recorded SHA-256 | Current Git content SHA-256 |
|---|---|---|
| `src/sd_residual.py` | `dc338ca5b07d50cd1328f02d44eab4be9f0c5966b919ecae1fd8769c4faa0eda` | `07271361d953af17b2973ee3fd26b6dd637ae84da401b9bcea92a0e4dc8c4bef` |
| `tests/test_sd_residual.py` | `f884156f495a8df952218392fdab095d7e288507d4a9f2d5290f84deecb21a5b` | `6c08fbab158cfd51e2db3f315018b617ed68ae2687c0049b94bdc8a8691a2e6e` |
| `provenance/phase4-environment.txt` | `4f601c5e9f55d3bb83c368d20c55742523b29c455691f61d0db58355e80b2cb9` | `1659763dda27de6ab27273c00a98c57a5117cbc47a6caaf4db96e22b1f3b2adf` |
| `results/phase4-sd-001/spectral-n8-h0.003125-a0.2.json` | `ba6a6f126a0a2d28022d6d622eb7af2ce2ab02c684de317360a47f76511267ca` | `3dcd40ed0e17403a44ba68e5a918473d6359ad9511949bfe4980dd906c53bc92` |

### Phase-IV multi-configuration run

| File | Recorded SHA-256 | Current Git content SHA-256 |
|---|---|---|
| `src/run_multiconfig_sd.py` | `cb56034111ebca1ddaa405ee089af210c1098e89c76e7da34f7aa4db3c9076d5` | `134d0735a64f485f2f3d5fbac468ee05bd5e1edf9a631da2a920a26b19497004` |
| `tests/test_multiconfig_sd.py` | `ef5a278bfba37309dc79a7a4184dc0ceedeb9dfb0621cc376b4823772ec1d186` | `11cec1867380338e3dc267c8940bce48e409fd0a4b2c019f9290ee3cfe5ae253` |
| `provenance/phase4-multiconfig-environment.txt` | `fee0fa38e28415d8acb7218654c263a72e9293d629f352c5c20972400329dbef` | `53089f5f2e1c658145c5deb224df551b87e08ab9a70233351dc4477ed0745ac1` |
| `results/phase4-multiconfig-001/A_reference.json` | `26fb680158b18d8699d78b50e46db4d17ac714e64261863696c735cd54c9b4d7` | `1b376fcdd26ffb02d5c1f2f9ca0da0b9875839b873e947bd01162158308ab9d4` |

The source and test files were first added in the Phase-IV implementation commit. Their current Git blobs do not match the run-time hashes recorded in the run manifests. The exact source/test byte snapshots that produced the archived outputs are not identified by the committed history currently available.

The two Phase-IV run-manifest files themselves were rehashed in their external checksum lists after the earlier manifest-path corrections. That repair does not resolve the mismatches in the source, test, environment, and raw-result entries.

## 3. Phase VI — open PR #6

The Phase-VI run manifest and checksum file also contain stale hashes.

| File | Recorded SHA-256 | Current Git content SHA-256 |
|---|---|---|
| `src/ctp_sd_all_branches.py` | `bb7251f8ce111aec69d5ca4b8e5a5063d43296ea36b36c2240b99c4c7e9f489a` | `16d69c8729cd3a0d204359839796028adaba60873b19aaeac5e009b70aee10e3` |
| `tests/test_ctp_sd_all_branches.py` | `bced0a5b809f6f32ed42e11e87513bf558e6e93ff885a3f0e1f17ebd85f24062` | `ffa762558b6c1ec46d03789c6df5165904479968cfcdf64993471dea8f19894f` |
| `results/phase6-ctp-sd-001/run-manifest.json` | `0f8c8cdfd97e59424ccbdb4a03d17507d354a57fa079420f8fd555527a4f8f50` | `54bfd2fe0316402418926cc9277994e40af448657adc9f68933bef62001db983` |
| `provenance/phase6-environment.txt` | `2d57c3f11facaf9f4225a076c62efea205f07e414244513b6191b6d9c5805a35` | `219e99601fe74bed1d342f3b961d430c05fe34e3f882d5733a7aa6844cd9235e` |
| `results/phase6-ctp-sd-001/all16-n8.json` | `fbc9d00a7a9f86af553ed0ac0cd3fd70de043d35a5b27694dfb9b3d13c9a199c` | `7f5c90e3def6d391702bcd757c34d98cf6ef8afcc34475d42e17f42848d7e250` |
| `results/phase6-kcut-scan-001/K1-N5.json` | `09ecc638a63539e58e08f070e6d8a591f48d0826020cb24bb6c38667b93fd34c` | `51350402e95d99d0272e950dc889cf4b3a4eadecae94be24ae5c203b82312f08` |

The Phase-VI `SHA256SUMS.txt` also repeats the `results/phase6-ctp-sd-001/summary.json` entry. The source and test paths were first committed in the single Phase-VI PR commit, and their current Git blobs do not match the run hashes.

The archived test-output file records 20/20 tests passed. That is retained as a historical run report; the exact source/test revision that produced it is not established by the current repository snapshot.

## 4. Disposition

1. Keep all existing numerical outputs, source files, run manifests, and checksum files unchanged as historical records.
2. Treat Phase-IV source-to-result linkage as **not verified** pending recovery of the exact run-time source/test/environment snapshots or a source-pinned rerun.
3. Keep Phase-VI PR #6 **Draft / unmerged**. Its all-CTP and K-cut values remain historical diagnostics until the source, tests, environment, and raw outputs are reconciled.
4. Do not replace the recorded hashes with hashes of the current files. That would assert that existing outputs were produced by code revisions for which no matching run record exists.
5. Recovery must use a new immutable run ID if recalculation is required. Record the exact source commit, source and test SHA-256, input/configuration hashes, runtime/hardware, native outputs, test output, convergence checks, and independent physics checks. Generate the run manifest and external checksum file from the same frozen tree.
6. The current ChatGPT Linux review environment could not resolve github.com for a fresh clone. No new Phase-IV or Phase-VI calculation or test run is claimed in this audit.

## 5. Scope boundary

This audit changes no physics source, raw result, input, or numerical value. It records a concrete archival-integrity issue and defines the recovery gate. The Phase-IV numbers remain visible as historical diagnostics; their byte-aligned provenance is pending.
