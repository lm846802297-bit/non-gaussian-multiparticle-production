# K=5, Nmax=6 acceptance plan

## Fixed model
- Finite-volume 1+1D normal-ordered real scalar `lambda(t) phi^4`.
- K=5, Nmax=6, expected Fock dimension 12,376.
- m=1, L=20, lambda0=0.1, T=1, t_initial=-12.
- Events: (1,0), (0.5,1), (-0.5,2), (-1,3); all 16 CTP assignments.
- Same free-mass Wick-ordering prescription and projected cubic source as Phase VII.

## Runs
1. CF4/Chebyshev all-16 CTP run with maximum steps 0.1 and 0.05, all three stencils h=0.00625, 0.003125, 0.0015625; retain state checkpoints.
2. Independent chronological-path DOP853 all-16 run with rtol=2e-10, atol=2e-12, max_step=0.1; retain all seven primitive moments.
3. Single-vector versus block-prefix bridge at CF4 maximum step 0.05.
4. Compare N6 to archived N7 all-16 DOP853 and CF4 results; compare N5 to N6 for the all-forward `++++` component.

## Predeclared numerical acceptance
- CF4 dt=0.05 versus independent DOP853: maximum relative difference <=1e-3 for F4c, M33, connected source, and each of the seven primitive moments, over all 16 branches.
- CF4 dt=0.1 versus dt=0.05: maximum relative difference <=1e-4 for F4c, M33, connected source, and the seven primitive moments, over all 16 branches.
- CTP complementary-conjugation and largest-time identity errors <=1e-12 absolute.
- Independent DOP853 complementary-conjugation and largest-time identity errors <=1e-12 absolute; zero-insertion vacuum norm error <=1e-12.
- Single-vector bridge: maximum state L2 error <=1e-12 and maximum raw-moment absolute error <=1e-12.
- Schwinger-Dyson residual is reported branchwise; maximum relative residual <=1e-3 is the numerical equation-of-motion acceptance threshold.

## Fock convergence classification
- Compare N5->N6 on `++++` for F4c, M33, and connected source.
- Compare N6->N7 on all 16 branches for the same three observables.
- Label the K=5 point `stable at 1e-3` only if both comparisons have maximum relative changes <=1e-3. Otherwise record the measured changes and schedule Nmax=8; do not claim convergence.

## Provenance
- Preserve exact source files and hashes, input hashes, runtime environment, CPU/memory, thread variables, native JSON outputs, checkpoints, and logs.
- No existing N7 or N5 result is recomputed.