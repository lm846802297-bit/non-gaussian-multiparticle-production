# K=5, Nmax=7 full acceptance

Status: local numerical acceptance complete. PR #22 now contains the branchwise JSON outputs, analysis, runner sources, input records, logs, test replay, and provenance. The two CF4 state checkpoints and full source tree are included in the self-contained native bundle.

## Fixed configuration
- Model: finite-volume 1+1D normal-ordered real scalar \(\lambda(t)\phi^4\).
- Parameters: K=5, Nmax=7, basis dimension 31,824; m=1, L=20, lambda0=0.1, T=1.
- Events: \(((1,0),(0.5,1),(-0.5,2),(-1,3))\).
- All 16 CTP branches.
- The archived N=7 DOP853 central-time baseline is reused, not recomputed.

## Provenance and source identity
- Original `phase7-cutoff-scan-001.tar.xz`: SHA-256 `e8e720bcb253ddd9bfd657e42a0902226a5a2dbb07a81c3b39560f1bd78a8b87`; included in the native bundle.
- Original archive native-output manifest: 20/20 SHA-256 checks passed.
- All 11 code/input entries in `provenance/SHA256SUMS-sources.txt` match their pinned SHA-256 values. GitHub-origin files also carry exact Git blob SHA-1 values in RUN_MANIFEST.
- `gate_cf4.py` is a reconstructed Phase-VII-compatible CF4/Chebyshev adapter, not an original recovered Phase VII runner. Its exact Git blob and SHA-256 are recorded.
- `direct_moments.py` independently propagates chronological insertion paths and retains the seven primitive moments before connected subtraction.
- The exact archived N=7 baseline JSON is included in the GitHub PR under `inputs/k5-n7.json`.
- The original Phase VII test suite was replayed from the bundled source tree: **13/13 PASS**. The two Phase VI dependencies absent from the original tar archive (`sd_residual.py` and `ctp_sd_all_branches.py`) were restored from their pinned Git blobs and their SHA-256 values verified before replay.

## 1. CF4/Chebyshev, all 16 branches

Both propagation maximum steps (0.1, 0.05) were run with all three time-difference stencils (0.00625, 0.003125, 0.0015625).

Fine propagation step 0.05, compared with archived DOP853:

| Quantity | Maximum relative difference |
|---|---:|
| \(F_{4,c}\) | \(3.4202141\times10^{-8}\) |
| \(M_{33}\) | \(4.5169911\times10^{-10}\) |
| Connected composite source | \(3.4002055\times10^{-10}\) |
| Analytic SD residual | \(8.7566949\times10^{-5}\) |

The last row is the relative difference between the two methods' analytic SD-residual values. Full branchwise values are in `results/cf4-k5-n7.json`.

## 2. Independent DOP853 seven primitive moments

All 16 branches were independently evaluated, retaining `M33`, `M31_01`, `M31_02`, `M31_03`, `F2_23`, `F2_13`, and `F2_12` before connected subtraction.

At CF4 max-step 0.05, maximum relative differences across branches:

| Primitive | Maximum relative difference |
|---|---:|
| `M33` | \(4.5170039\times10^{-10}\) |
| `M31_01` | \(2.1750472\times10^{-7}\) |
| `M31_02` | \(1.2742836\times10^{-7}\) |
| `M31_03` | \(7.1728476\times10^{-8}\) |
| `F2_23` | \(1.5787013\times10^{-14}\) |
| `F2_13` | \(2.0801452\times10^{-14}\) |
| `F2_12` | \(2.8122056\times10^{-13}\) |

Independent DOP853 versus archived N=7 DOP853:
- \(F_{4,c}\): maximum relative difference \(2.5833583\times10^{-12}\).
- \(M_{33}\): maximum relative difference \(1.2879555\times10^{-15}\).
- Connected composite source: maximum relative difference \(1.7692153\times10^{-15}\).

## 3. Single-vector versus block-prefix bridge

| CF4 max step | Maximum state L2 error | Maximum raw-moment absolute error |
|---:|---:|---:|
| 0.1 | 0 | \(2.1800498\times10^{-15}\) |
| 0.05 | 0 | \(2.1240724\times10^{-15}\) |

Both bridge assertions pass the \(10^{-12}\) threshold.

## 4. Six shifted-time DOP853 samples

Six independent samples at \(t_1\pm h\) were generated for all 16 branches and seven primitive moments, for \(h=0.00625\), 0.003125, and 0.0015625. The archived central-time N=7 result was reused.

| h | Max absolute difference of reconstructed \(d^2F_{4,c}\) vs analytic CF4 | Max relative difference | Max shifted-DOP853 SD relative residual |
|---:|---:|---:|---:|
| 0.00625 | \(2.1303719\times10^{-9}\) | \(2.2082451\times10^{-5}\) | \(4.1610394\times10^{-5}\) |
| 0.003125 | \(5.3804602\times10^{-10}\) | \(5.2667799\times10^{-6}\) | \(1.0781663\times10^{-5}\) |
| 0.0015625 | \(1.4272207\times10^{-10}\) | \(1.1398474\times10^{-5}\) | \(3.3288916\times10^{-6}\) |

## 5. Runtime and test replay
- Python 3.13.5; NumPy 2.3.5; SciPy 1.17.0.
- Linux 6.18.64, x86_64; AMD EPYC 9V74; 5 logical CPUs; 5.8 GiB RAM.
- The CF4 native run record specifies `OPENBLAS_NUM_THREADS=1` and `OMP_NUM_THREADS=1`. The independent DOP853 runner does not record these variables; the separate environment snapshot taken during provenance capture reports them unset.
- Original Phase VII unit tests: 13/13 PASS; replay log is in `provenance/test-replay-20261205.txt`.
- Native state checkpoints for both CF4 maximum steps are retained in the self-contained bundle as NPZ files.

## Acceptance disposition

The fixed-cutoff cross-method criterion (<1e-3), seven-moment branchwise comparison, CTP identities, algebraic reconstruction, and single-vector bridge criterion (<1e-12) pass. The original N=7 DOP853 baseline was reused; N=6 acceptance was not repeated.

The GitHub PR contains all native JSON outputs, the analysis and execution scripts, exact runner sources, inputs, logs, and source/output checksums. The self-contained native bundle additionally contains the original Phase VII archive, full extracted source/test tree, and both NPZ state checkpoints.

Native bundle SHA-256: `5f9fc497f7672424a0359e35f9d9937d777343de77a4eb4aac9f3ce74a8587d5` (29,322,189 bytes).
