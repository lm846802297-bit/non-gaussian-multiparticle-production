# K=5, Nmax=6 matched-Fock acceptance

## Result

The K=5, Nmax=6 calculation is complete locally. It has been compared with the already archived K=5, Nmax=7 baseline. The N=7 baseline was reused, not recomputed.

## Fixed setup

- Model: finite-volume 1+1D normal-ordered real scalar \(\lambda(t)\phi^4\).
- Parameters: \(m=1\), \(L=20\), \(\lambda_0=0.1\), \(T=1\).
- Momentum cutoff: \(K=5\), hence \(\Lambda/m=\pi/2\approx1.5707963\).
- Fock cutoff: \(N_{\max}=6\), dimension 12,376; N=7 reference dimension 31,824.
- All 16 CTP branch assignments and the same four noncoincident events.

## Cross-method validation at N=6

CF4/Chebyshev (max step 0.05) versus independently propagated DOP853 chronological insertion paths:

| Quantity | Maximum relative difference |
|---|---:|
| \(F_{4,c}\) | \(3.41848\times10^{-8}\) |
| \(M_{33}\) | \(4.51699\times10^{-10}\) |
| Connected composite source | \(3.39989\times10^{-10}\) |
| \(M_{31}^{(1)}\) | \(2.17506\times10^{-7}\) |
| \(M_{31}^{(2)}\) | \(1.27433\times10^{-7}\) |
| \(M_{31}^{(3)}\) | \(7.17302\times10^{-8}\) |
| Two-point pair moments | \(2.51\times10^{-13}\) or smaller |

The independent DOP853 run evaluates all 16 signed assignments. Complementary-branch conjugation errors are exactly zero at stored precision; largest-time identity errors are at most \(7.08\times10^{-17}\) for the two-point terms and below \(2.89\times10^{-17}\) for \(F_{4,c}\).

## Fock-cutoff convergence: N=6 to N=7

Using independent DOP853 results for both cutoffs:

| Observable | Maximum relative change across all 16 branches |
|---|---:|
| \(F_{4,c}\) | \(3.02970\times10^{-5}\) |
| \(M_{33}\) | \(3.68264\times10^{-6}\) |
| Connected composite source | \(3.72667\times10^{-6}\) |

The CF4 comparison gives the same changes to the displayed precision. This establishes strong N=6 to N=7 stability for the reported observables at K=5.

## Propagation and time-stencil checks

The central observables are stable when the CF4 maximum step is halved from 0.1 to 0.05: maximum relative changes are \(4.96\times10^{-7}\) for \(F_{4,c}\), \(6.85\times10^{-9}\) for \(M_{33}\), and \(5.54\times10^{-9}\) for the connected source.

At the finer propagation step, maximum relative Schwinger-Dyson residuals over all 16 branches are:

| Time stencil h | Maximum relative SD residual |
|---:|---:|
| 0.00625 | \(4.45579\times10^{-5}\) |
| 0.003125 | \(1.34857\times10^{-5}\) |
| 0.0015625 | \(8.05515\times10^{-6}\) |

The analytic central-time residual maximum is \(7.98984\times10^{-6}\). The finite-difference discrepancy against the analytic derivative decreases with stencil refinement.

## Reproducibility

- Native CF4 output for both step sizes and both NPZ state checkpoints are retained.
- Independent DOP853 seven primitive moments are retained in a separate JSON file.
- The exact patched CF4 runner, direct-moment runner, optimized operator sources, analysis script, and direct-run wrapper are retained with SHA-256 fingerprints.
- Runtime environment and numerical parameters are recorded in `RUN_MANIFEST.json` and `provenance/environment.txt`.
- The N=7 baseline is included by reference and copied into the package; its original SHA-256 is retained in the previous N=7 acceptance manifest.

## Acceptance disposition

The K=5, Nmax=6 matched-Fock point passes the cross-method comparison, all-16-branch identities, CF4 step refinement, and three-stencil residual refinement. The maximum N=6 to N=7 change in the principal connected source is \(3.73\times10^{-6}\). The next distinct task is to extend the matched-Fock scan to K=6 with a higher Fock cutoff, using the same fixed Wick-ordering prescription.
