# K=5, Nmax=6 full CTP Fock-convergence acceptance

Status: local numerical acceptance completed. The calculation reuses the archived K=5,Nmax=7 DOP853 and CF4 results and the existing K=5,Nmax=5 all-forward result; none of those runs was repeated.

## Fixed model and basis

- Finite-volume 1+1D normal-ordered real scalar `lambda(t) phi^4` model.
- `K=5`, `Nmax=6`, Fock dimension `12,376`.
- `m=1`, `L=20`, `lambda0=0.1`, `T=1`, `t_initial=-12`.
- Events: `((1,0),(0.5,1),(-0.5,2),(-1,3))`; all 16 CTP branch assignments.
- Same free-mass Wick-ordering prescription and projected normal-ordered cubic source as Phase VII.
- Fock dimension formula: `D(K,Nmax)=binom(2K+1+Nmax,Nmax)`.

## Numerical engine validation

The CF4/Chebyshev calculation used maximum propagation steps `0.1` and `0.05`, with all three time stencils `h=0.00625`, `0.003125`, and `0.0015625`. The independent DOP853 calculation propagated chronological insertion paths separately and retained all seven primitive moments for all 16 branches.

At CF4 maximum step `0.05`, the maximum relative differences against independent DOP853 were:

| Observable | Maximum relative difference |
|---|---:|
| `F4c` | `3.41868e-8` |
| `M33` | `4.51699e-10` |
| Connected composite source | `3.39989e-10` |
| `M31_01` | `2.17506e-7` |
| `M31_02` | `1.27433e-7` |
| `M31_03` | `7.17302e-8` |
| `F2_23` | `1.48774e-14` |
| `F2_13` | `2.32868e-14` |
| `F2_12` | `2.49877e-13` |

CF4 step refinement from `0.1` to `0.05` gave maximum relative differences of `4.95512e-7` for `F4c`, `6.85144e-9` for `M33`, `5.54246e-9` for the connected source, and at most `3.26428e-6` among the seven primitive moments.

## CTP identities and Schwinger-Dyson residuals

- CF4 complementary-branch conjugation error: zero at stored precision.
- CF4 largest-time identity error: at most `3.01e-16` absolute.
- Independent DOP853 complementary-branch conjugation error: zero at stored precision.
- Independent DOP853 largest-time identity error: `7.08e-17` absolute.
- Zero-insertion vacuum norm absolute error: `2.22e-16`.
- Maximum analytic SD relative residual: `7.98985e-6`.

Maximum finite-difference SD relative residuals at CF4 step `0.05` were:

| `h` | Maximum relative SD residual |
|---:|---:|
| `0.00625` | `4.45735e-5` |
| `0.003125` | `1.35674e-5` |
| `0.0015625` | `8.16467e-6` |

## Independent single-vector bridge

At CF4 maximum step `0.05`:
- Maximum state L2 error: `0`.
- Maximum raw-moment absolute error: `2.11380e-16`.
- Separately propagated vector calls: `15`.

## Fock-cutoff comparison

The existing `Nmax=5` all-forward result and the new `Nmax=6` `++++` DOP853 result give:

| Observable | Maximum relative change, N5 to N6 |
|---|---:|
| `F4c` | `2.23674e-3` |
| `M33` | `3.68963e-5` |
| Connected composite source | `3.69228e-5` |

Across all 16 branches, the maximum relative changes from the new `Nmax=6` DOP853 result to the archived `Nmax=7` DOP853 result are:

| Observable | Maximum relative change, N6 to N7 |
|---|---:|
| `F4c` | `3.02970e-5` |
| `M33` | `3.68264e-6` |
| Connected composite source | `3.72667e-6` |

The all-16 N6-to-N7 comparison is stable below `1e-3`. The N5-to-N6 all-forward `F4c` change is `0.2237%`, above the predeclared `0.1%` cutoff-convergence criterion. The K=5 point is therefore classified as **not yet stable at `1e-3`**.

The total-particle cutoff preserves the `Z2` parity of the `phi^4` Hamiltonian. Increasing `Nmax` from 5 to 6 adds the even `N=6` sector; increasing from 6 to 7 adds the odd `N=7` sector. The small N6-to-N7 change shows that the newly added odd sector is already well controlled, while the N5-to-N6 result identifies the even sector as the next cutoff contribution to resolve. The next calculation is `Nmax=8`, which adds the even `N=8` sector.

## Runtime and provenance

- Python `3.13.5`; NumPy `2.3.5`; SciPy `1.17.0`.
- Linux `6.18.64`, x86_64; AMD EPYC 9V74; 5 logical CPUs; approximately 5.8 GiB RAM.
- `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, `MKL_NUM_THREADS=1` were set for the N6 CF4, DOP853, and vector-bridge commands.
- CF4 operator construction: `24.76 s`; CF4 runs: `2.46 s` (`dt=0.1`) and `3.88 s` (`dt=0.05`).
- Independent DOP853 run: `48.11 s`.
- Single-vector bridge: `29.64 s`.
- Hamiltonian Hermiticity error: `1.39e-17`.
- Exact runner and operator source fingerprints, input hashes, environment, native JSON outputs, logs, and both CF4 state checkpoints are included.
- The original Phase VII 13/13 test replay is reused from the unchanged source baseline; no source or test code was modified.

## Acceptance disposition

All predeclared numerical-engine criteria pass: cross-engine moment comparisons, CF4 step refinement, CTP identities, SD residual threshold, and the single-vector bridge. The Fock-convergence criterion does not yet pass because the N5-to-N6 `F4c` change is `2.23674e-3`. Nmax=8 is the next targeted calculation; N5, N6, and N7 results remain archived and will be reused.