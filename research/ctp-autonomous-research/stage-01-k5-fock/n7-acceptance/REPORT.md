# K=5, Nmax=7 full acceptance

Status: numerical acceptance completed locally. The existing N=7 DOP853 central-time baseline was reused; it was not recomputed.

## Fixed configuration
- K=5, Nmax=7; basis dimension 31,824.
- m=1, L=20, lambda0=0.1, T=1.
- Events: ((1,0),(0.5,1),(-0.5,2),(-1,3)).
- All 16 CTP branches.

## Provenance
- Original Phase VII archive SHA-256: e8e720bcb253ddd9bfd657e42a0902226a5a2dbb07a81c3b39560f1bd78a8b87.
- Original native-output checksum manifest: 20/20 PASS.
- Original Phase VII source manifest: all source hashes match.
- Pinned ctp_sd_all_branches.py: Git blob 4a829bec5cf295032808ab28f13684d86bea5bea; SHA-256 16d69c8729cd3a0d204359839796028adaba60873b19aaeac5e009b70aee10e3.
- Original Phase VII test replay: 13/13 PASS.

## CF4/Chebyshev: all branches, two propagation steps, three time stencils
For dt=0.05 versus archived DOP853, maximum relative differences:
- F4c: 3.4202141e-8
- M33: 4.5169911e-10
- Connected composite source: 3.4002055e-10
- Analytic SD residual: 8.7566949e-5

Both dt=0.1 and 0.05 were run with h=0.00625, 0.003125, 0.0015625.

## Independent DOP853: seven primitive moments
All 16 branches independently propagated; M33, M31_01, M31_02, M31_03, F2_23, F2_13, F2_12 were retained before connected subtraction.

At CF4 dt=0.05, maximum relative differences across branches:
- M33: 4.5170039e-10
- M31_01: 2.1750472e-7
- M31_02: 1.2742836e-7
- M31_03: 7.1728476e-8
- F2_23: 1.5787013e-14
- F2_13: 2.0801452e-14
- F2_12: 2.8122056e-13

Independent DOP853 versus archived DOP853:
- F4c: 2.5833583e-12 maximum relative difference
- M33: 1.2879555e-15
- Connected source: 1.7692153e-15

## Single-vector versus block-prefix
- dt=0.1: max state L2 error 0; max moment absolute error 2.1800498e-15.
- dt=0.05: max state L2 error 0; max moment absolute error 2.1240724e-15.
Both are below 1e-12.

## Six shifted-time DOP853 samples
Six independent samples at t1 +/- h for h=0.00625, 0.003125, 0.0015625 were generated for all branches and seven moments. The archived central-time baseline was reused.

| h | Max absolute difference of reconstructed d2F4c vs analytic CF4 | Max relative difference | Max shifted SD relative residual |
|---:|---:|---:|---:|
| 0.00625 | 2.1303719e-9 | 2.2082451e-5 | 4.1610394e-5 |
| 0.003125 | 5.3804602e-10 | 5.2667799e-6 | 1.0781663e-5 |
| 0.0015625 | 1.4272207e-10 | 1.1398474e-5 | 3.3288916e-6 |

## Runtime
Python 3.13.5; NumPy 2.3.5; SciPy 1.17.0; Linux 6.18.64 x86_64; 5 logical CPUs; 5.8 GiB RAM. OPENBLAS_NUM_THREADS=1; OMP_NUM_THREADS=1.

## Acceptance
- Fixed-cutoff cross-method errors are below 1e-3.
- Seven signed primitive moments are retained and compared branchwise.
- Branch identities and algebraic reconstruction were checked.
- Single-vector bridge errors are below 1e-12.
- Existing N=7 DOP853 baseline reused; N=6 acceptance not repeated.

The full native local result bundle is 28 MiB and has SHA-256 5b5b99801aca04926a85ed010ac04e5746b46ed0e355af162099fba47311f3b6. It contains CF4 JSON and checkpoints, direct DOP853 JSON, six shifted DOP853 samples, bridge outputs, environment record, run manifest and SHA256SUMS. The bundle is retained in the local run environment; the Git PR contains this report and its manifest.
