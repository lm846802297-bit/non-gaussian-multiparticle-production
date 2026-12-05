# K=5, Nmax=8 full CTP Fock-convergence acceptance

Status: local numerical acceptance completed. The K=5 sequence Nmax=6,7,8 is now available on the same finite-volume model and event configuration. N6 and N7 inputs were reused from their archived results; neither was recomputed in this run.

## Fixed model and basis

- Finite-volume 1+1D normal-ordered real scalar `lambda(t) phi^4` model.
- `K=5`, `Nmax=8`, Fock dimension `75,582`.
- `m=1`, `L=20`, `lambda0=0.1`, `T=1`, `t_initial=-12`.
- Events: `((1,0),(0.5,1),(-0.5,2),(-1,3))`; all 16 CTP branch assignments.
- Same free-mass Wick-ordering prescription and projected normal-ordered cubic source as Phase VII.
- Fock dimension formula: `D(K,Nmax)=binom(2K+1+Nmax,Nmax)`.

## Numerical engine validation

The CF4/Chebyshev calculation used maximum propagation steps `0.1` and `0.05`, with time stencils `h=0.00625`, `0.003125`, and `0.0015625`. The independent DOP853 calculation propagated chronological insertion paths separately and retained all seven primitive moments for all 16 branches.

At CF4 maximum step `0.05`, the maximum relative differences against independent DOP853 were:

| Observable | Maximum relative difference |
|---|---:|
| `F4c` | `3.41861e-8` |
| `M33` | `4.51664e-10` |
| Connected composite source | `3.40012e-10` |
| `M31_01` | `2.17508e-7` |
| `M31_02` | `1.27428e-7` |
| `M31_03` | `7.17280e-8` |
| `F2_23` | `2.80465e-14` |
| `F2_13` | `4.13998e-14` |
| `F2_12` | `2.56781e-13` |

CF4 step refinement from `0.1` to `0.05` gave maximum relative differences of `4.95550e-7` for `F4c`, `6.85126e-9` for `M33`, `5.54237e-9` for the connected source, and at most `3.26432e-6` among the seven primitive moments.

## CTP identities and Schwinger-Dyson residuals

- CF4 complementary-branch conjugation error: zero at stored precision.
- CF4 largest-time identity error: at most `1.52e-15` absolute.
- Independent DOP853 complementary-branch conjugation error: zero at stored precision.
- Independent DOP853 largest-time identity error: at most `1.31e-16` absolute.
- Zero-insertion vacuum norm absolute error: `1.33e-15`.
- Maximum analytic SD relative residual: `2.47215e-8`.

Maximum finite-difference SD relative residuals at CF4 step `0.05` were:

| `h` | Maximum relative SD residual |
|---:|---:|
| `0.00625` | `4.13221e-5` |
| `0.003125` | `1.02616e-5` |
| `0.0015625` | `3.97605e-6` |

## Independent single-vector bridge

At CF4 maximum step `0.05`:
- Maximum state L2 error: `0`.
- Maximum raw-moment absolute error: `3.30586e-15`.
- Separately propagated vector calls: `15`.

## Fock-cutoff convergence

All 16 CTP branches were compared between adjacent cutoffs using independent DOP853 results.

| Observable | N6 to N7 maximum relative change | N7 to N8 maximum relative change |
|---|---:|---:|
| `F4c` | `3.02970e-5` | `1.96502e-6` |
| `M33` | `3.68264e-6` | `1.57870e-7` |
| Connected composite source | `3.72667e-6` | `1.51756e-7` |

Both adjacent all-16-branch comparisons are below the predeclared `1e-3` threshold for all three observables. The high-cutoff sequence `Nmax=6,7,8` is therefore **stable at `1e-3`** for `F4c`, `M33`, and the connected composite source.

The earlier all-forward `Nmax=5` to `Nmax=6` change in `F4c` was `2.23674e-3`; the N6-to-N7 and N7-to-N8 changes fall by two further orders of magnitude. The two successive high-cutoff increments test both parity sectors: N6 to N7 adds the odd `N=7` sector, while N7 to N8 adds the even `N=8` sector. Both contributions are small at the chosen benchmark.

## Runtime and provenance

- Python `3.13.5`; NumPy `2.3.5`; SciPy `1.17.0`.
- Linux `6.18.64`, x86_64; AMD EPYC 9V74; 5 logical CPUs; approximately 5.8 GiB RAM.
- `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, `MKL_NUM_THREADS=1` were set for the N8 CF4, DOP853, and vector-bridge commands.
- CF4 operator construction: `185.84 s`; CF4 runs: `27.64 s` (`dt=0.1`) and `46.15 s` (`dt=0.05`).
- Independent DOP853 run: `355.08 s` total, including `303.59 s` for Hamiltonian/projected-cubic construction.
- Single-vector bridge: `228.37 s` total, including operator construction.
- Hamiltonian Hermiticity error: `5.55e-17`.
- Exact runner and operator source fingerprints, N6/N7 comparison inputs, environment, native JSON outputs, logs, and both CF4 state checkpoints are included.
- The two stored deflated NPZ checkpoints are lossless ZIP recompressions of the original NPZ files; every contained NumPy array was verified bitwise equal to the original checkpoint. Original checkpoint hashes and compressed checkpoint hashes are recorded in `RUN_MANIFEST.json`.
- The original Phase VII 13/13 test replay is reused from the unchanged source baseline; no source or test code was modified.

## Acceptance disposition

All predeclared numerical-engine criteria pass: cross-engine moment comparisons, CF4 step refinement, CTP identities, SD residual threshold, and the single-vector bridge. The high-cutoff Fock sequence N6 to N8 is stable at `1e-3` across all 16 CTP branches for the three target observables. The K=5 Fock-truncation convergence stage is complete at the predeclared precision.

The next independent cutoff study is momentum-cutoff convergence in `K`, starting from the validated high-particle-number benchmark.