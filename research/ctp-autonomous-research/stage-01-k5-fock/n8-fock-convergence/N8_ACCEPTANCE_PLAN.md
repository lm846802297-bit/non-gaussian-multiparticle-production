# K=5, Nmax=8 acceptance plan

## Fixed model
- Finite-volume 1+1D normal-ordered real scalar `lambda(t) phi^4`.
- K=5, Nmax=8, expected Fock dimension 75,582.
- m=1, L=20, lambda0=0.1, T=1, t_initial=-12.
- Events: (1,0), (0.5,1), (-0.5,2), (-1,3); all 16 CTP assignments.
- Same free-mass Wick-ordering prescription and projected cubic source as Phase VII.

## Runs
1. CF4/Chebyshev all-16 CTP at maximum steps 0.1 and 0.05, with stencils 0.00625, 0.003125, 0.0015625 and native state checkpoints.
2. Independent chronological-path DOP853 all-16 run with rtol=2e-10, atol=2e-12, max_step=0.1; retain all seven primitive moments.
3. Single-vector versus block-prefix bridge at CF4 maximum step 0.05.
4. Compare N8 with archived N7 all-16 results and with the new N6 all-16 results.

## Predeclared numerical acceptance
- CF4 dt=0.05 versus independent DOP853: maximum relative difference <=1e-3 for F4c, M33, connected source, and all seven primitive moments over all 16 branches.
- CF4 dt=0.1 versus dt=0.05: maximum relative difference <=1e-4 for F4c, M33, connected source, and all seven primitive moments over all 16 branches.
- CTP complementary-conjugation and largest-time identity errors <=1e-12 absolute.
- Independent DOP853 complementary-conjugation and largest-time identity errors <=1e-12 absolute; zero-insertion vacuum norm error <=1e-12.
- Single-vector bridge: maximum state L2 error <=1e-12 and maximum raw-moment absolute error <=1e-12.
- Maximum SD relative residual <=1e-3.

## Fock convergence classification
- Compare N6->N7 and N7->N8 across all 16 branches for F4c, M33, and connected source.
- The even sector is extended at Nmax=8; report the N7->N8 change as the next even-sector boundary test.
- Classify the high-cutoff sequence as stable at 1e-3 only if both adjacent all-16 comparisons are <=1e-3 for all three observables. Preserve the N5->N6 all-forward change as a lower-cutoff reference.

## Provenance
- Preserve exact source files and hashes, input hashes, runtime environment, CPU/memory, thread variables, native JSON outputs, checkpoints, and logs.
- Reuse N6 and N7 results without recomputation.