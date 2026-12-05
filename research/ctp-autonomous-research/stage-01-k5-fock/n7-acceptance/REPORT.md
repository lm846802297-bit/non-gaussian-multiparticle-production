# K=5, Nmax=7 full acceptance

Status: local numerical acceptance complete; this PR records the result and provenance.

## Scope
- Model: finite-volume 1+1D normal-ordered real scalar lambda(t) phi^4.
- Parameters: K=5, Nmax=7, m=1, L=20, lambda0=0.1, T=1.
- Event configuration: ((1,0),(0.5,1),(-0.5,2),(-1,3)).
- Fock basis dimension: 31,824; all 16 CTP branches retained.
- The archived N=7 DOP853 baseline was reused, not recomputed.

## Integrity and replay
- Original Phase VII archive SHA-256: e8e720bcb253ddd9bfd657e42a0902226a5a2dbb07a81c3b39560f1bd78a8b87.
- Original native-output checksum manifest: 20/20 PASS.
- Original Phase VII source manifest: all pinned source SHA-256 values match.
- Pinned src/ctp_sd_all_branches.py restored from historical Git blob 4a829bec5cf295032808ab28f13684d86bea5bea; SHA-256 16d69c8729cd3a0d204359839796028adaba60873b19aaeac5e009b70aee10e3.
- Original Phase VII test suite replay: 13/13 PASS.

## CF4/Chebyshev: all 16 branches
Propagation maximum steps 0.1 and 0.05 were both run, retaining h=0.00625, 0.003125, 0.0015625.

At max step 0.05, comparison with archived DOP853:
- F4c maximum relative difference: 3.4202141e-8.
- M33 maximum relative difference: 4.5169911e-10.
- Connected composite source maximum relative difference: 3.4002055e-10.
- Analytic SD residual maximum relative difference: 8.7566949e-5.

All are below the fixed 1e-3 cross-method threshold.

## Independent DOP853: seven primitive moments
All 16 branches were evaluated using independent chronological insertion paths. The seven separately retained moments are M33, M31_01, M31_02, M31_03, F2_23, F2_13, F2_12.

At CF4 max step 0.05, maximum relative differences across all branches:
- M33: 4.5170039e-10.
- M31_01: 2.1750472e-7.
- M31_02: 1.2742836e-7.
- M31_03: 7.1728476e-8.
- F2_23: 1.5787013e-14.
- F2_13: 2.0801452e-14.
- F2_12: 2.8122056e-13.

Independent DOP853 versus archived N=7 DOP853:
- F4c maximum relative difference: 2.5833583e-12.
- M33 maximum relative difference: 1.2879555e-15.
- Connected source maximum relative difference: 1.7692153e-15.

## Single-vector / block-prefix bridge
- max step 0.1: maximum state L2 error 0; maximum moment absolute error 2.1800498e-15.
- max step 0.05: maximum state L2 error 0; maximum moment absolute error 2.1240724e-15.
Both pass the 1e-12 threshold.

## Six shifted-time DOP853 samples
Six shifted runs were generated at t1 +/- h for all 16 branches and all seven primitive moments, for h=0.00625, 0.003125, 0.0015625. The archived central-time DOP853 record was reused.

Second derivative reconstructed from shifted DOP853 F4c, compared with the analytic CF4 central derivative:
| h | max absolute difference | max relative difference | max shifted SD relative residual |
|---:|---:|---:|---:|
| 0.00625 | 2.1303719e-9 | 2.2082451e-5 | 4.1610394e-5 |
| 0.003125 | 5.3804602e-10 | 5.2667799e-6 | 1.0781663e-5 |
| 0.0015625 | 1.4272207e-10 | 1.1398474e-5 | 3.3288916e-6 |

## Runtime
- Python 3.13.5; NumPy 2.3.5; SciPy 1.17.0.
- Linux 6.18.64, x86_64; 5 logical CPUs; 5.8 GiB RAM.
- OPENBLAS_NUM_THREADS=1; OMP_NUM_THREADS=1.

## Acceptance
The fixed-cutoff cross-method criterion (<1e-3), seven-moment branchwise comparison, branch identities, algebraic reconstruction, and single-vector bridge criterion (<1e-12) pass. No N=6 acceptance was repeated, and the existing N=7 DOP853 baseline was not rerun.

The full native result bundle, including the two CF4 state checkpoints, six shifted DOP853 outputs, raw moment data, environment record, run manifest, and SHA256SUMS, is retained in the accompanying local artifact. The bundle SHA-256 is 5b5b99801aca04926a85ed010ac04e5746b46ed0e355af162099fba47311f3b6.
