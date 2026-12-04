# Research Status

Last updated: 2026-11-22

## Current phase

Phase V: multi-configuration validation of the all-forward connected four-point Schwinger-Dyson equation in the finite-volume 1+1D normal-ordered time-dependent `lambda(t) phi^4` model.

## Completed

- Phase I: lowest-order Keldysh cut derivation and finite-volume perturbative benchmark.
- Phase II: exact two- and connected four-point Schwinger-Dyson hierarchy; finite-volume all-orders-in-projected-Hamiltonian dynamics; selected equal-time and unequal-time correlators.
- Phase III: all 16 CTP branch assignments for four selected spacetime configurations; Fock-cutoff convergence and CTP identities.
- Phase IV: direct projected normal-ordered six-field composite source and connected four-point SD residual for one noncoincident all-forward configuration.
- Phase V: repeated the six-field-source SD check for three noncoincident all-forward configurations with changed spatial positions and different ordering of the other three field insertions.

## Phase V quantitative validation

- Three configurations, each evaluated at time steps h=0.0125, 0.00625, and 0.003125.
- Relative SD residual at the finest h: A `6.12712e-6`, B `5.993999e-6`, C `5.502178e-6`.
- Residual ratios under h -> h/2 are approximately 4 for all configurations, consistent with second-order centered time differences.
- Richardson zero-step residual magnitudes: A `1.06645e-12`, B `4.63794e-13`, C `5.29827e-12`.
- Spatial finite-difference versus spectral derivative discrepancy at a=0.1: approximately `8.224e-5` for all three configurations.
- Independent Nmax=8 to 10 check for configuration B: relative changes in F4c, M33, and composite source are `7.64e-9`, `1.31e-9`, and `1.30e-9`.
- Three standalone reproduction runs (A/B/C at Nmax=8) match the aggregate raw results exactly; B was also rerun at Nmax=10.
- Combined Phase-IV and Phase-V automated tests: 12/12 passed.
- Hamiltonian Hermiticity residual: `2.78e-17`; evolved vacuum norm: `1.0000000000000016`.

## Remaining work

- Repeat the composite-source SD test for the other 15 CTP contour assignments.
- Extend the event configurations to a structured spacetime grid and more time-ordering patterns.
- Increase momentum-mode cutoff K and establish a controlled K convergence study.
- Compare controlled six-point closures (2PI/Bethe-Salpeter versus 4PI) against the finite-Hilbert reference.
- Complete continuum and infinite-volume extrapolations before making continuum-QFT claims.

## Scientific status

The Phase-V result demonstrates consistent all-forward connected four-point SD residual convergence across three selected noncoincident spacetime configurations, within the same finite-mode regulator. It is not a full CTP-branch validation, a dense spacetime solution, or a continuum/infinite-volume result. No final novelty claim is made.