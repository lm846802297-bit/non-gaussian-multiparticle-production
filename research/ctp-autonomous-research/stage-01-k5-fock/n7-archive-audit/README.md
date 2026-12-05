# K=5, Nmax=7, configuration A: archival audit only

This complements the fixed-Nmax=6 numerical acceptance on the same research
branch. It performs no time evolution and checks only byte-identified records
already present before this audit. Source inputs, Git blobs and SHA-256
are recorded in the JSON. A matched Fock change is not the same as a
fixed-cutoff solver comparison.

- Archived DOP853: 16 signed branches and all three FD steps, with
  complement conjugation, latest-time and residual-normalization checks
  passing. The worst relative no-stencil SD residual is 1.809e-6. The
  finite-difference maxima are 4.156e-5, 1.067e-5, and 3.298e-6. Signed
  branchwise slopes against the existing analytic residual vary,
  particularly at the finest stencil; no uniform second-order claim.
- Independent CF4/Taylor includes two propagation max steps, .10 and .05,
  but only one FD h=.003125 and the all-forward (++++) component. At .05,
  relative differences vs DOP853 are 1.949e-8 for F4c and 3.400e-10 for
  the connected source (both below 1e-3 in ++++ only). Its complex
  analytic SD residual differs from DOP853 by 2.03e-16 absolute.
- The Wick-source matrix check has max absolute discrepancy 1.665e-16
  with zero entries above 1e-14. It is not independent propagated-moment
  evidence.
- The matched A-case Nmax=6→7 maximum relative change across the 16
  branches (reference Nmax=6) is 3.030e-5 for F4c and 3.727e-6 for
  the connected source. These are adjacent finite-cutoff displacements
  only, not error bounds or evidence of continuum convergence.

**Open before acceptance at the N6 standard:** independent seven signed
primitive moments for every branch (the existing N7 CF4 files retain the
three products, not the separate factors); independent all-branch CF4
stencils and single-vector bridge at N7. The DOP853 N7 archive does not
contain the shifted correlators needed to reconstruct d2F4c independently
from its residual. Preserve the current data; do not rerun its existing
DOP853 sweep merely to repeat the reported numbers.

Replay from a clone of the research branch, with the checkout root as the
first argument and an output outside the repository:
```sh
python research/ctp-autonomous-research/stage-01-k5-fock/n7-archive-audit/audit_n7.py "$PWD" /tmp/n7-audit-replay.json
cmp /tmp/n7-audit-replay.json research/ctp-autonomous-research/stage-01-k5-fock/n7-archive-audit/audit.json
```


## Re-audit after Phase VII archive integration — 2026-12-05

PR #8 has now merged the original Phase-VII archive into main (merge commit `d30ea311b1eaba5eb76060f675c15290a427577e`). The original N7 run archive, all native outputs, and the source/test provenance are preserved byte-for-byte. This closes the archive-recovery task; the following are separate scientific acceptance gates.

### Existing N7 DOP853 evidence

The existing K=5,Nmax=7 DOP853 run covers all 16 CTP branches and three time-difference stencils. The maximum branchwise relative SD residuals are:

| Time stencil h | Maximum relative SD residual |
|---:|---:|
| 0.00625 | 4.16e-5 |
| 0.003125 | 1.067e-5 |
| 0.0015625 | 3.298e-6 |

The existing N6-to-N7 matched Fock comparison and N7 source-operator Wick identity check are retained as recorded. No rerun is required for these results.

### Existing N7 CF4 evidence

The separate CF4/Chebyshev run covers the all-forward `++++` branch at max steps 0.10 and 0.05. At 0.05, its comparison with the independent DOP853 record reports:
- F4c maximum relative difference: 1.95e-8
- M33 maximum relative difference: 4.47e-10
- connected source maximum relative difference: 3.40e-10
- analytic SD residual relative difference: 2.18e-6

This is a strong all-forward cross-check. It does not provide the full 16-branch CF4 acceptance matrix.

### Exact next scientific task

Reuse the N6-accepted runner and tests; parameterize them to K=5,Nmax=7. The acceptance target is:

1. CF4/Chebyshev propagation for all 16 CTP branches at max steps 0.10 and 0.05, retaining the three time stencils already used in the DOP853 archive.
2. Independent DOP853 evaluation of all seven signed primitive moments for all 16 branches (F2_12, F2_13, F2_23, M31_1, M31_2, M31_3, and M31_4), compared before forming cancellation-sensitive connected quantities.
3. N7 single-vector versus block-prefix bridge, with the same state and moment checks as the N6 acceptance.
4. DOP853 shifted F4c samples at t1±h so the second derivative can be reconstructed independently from raw correlators, rather than relying only on the archived residual.

The N6-accepted code already contains the relevant CF4 runner, direct-moment runner, and single-vector bridge. Reuse those implementations; do not regenerate the N7 DOP853 sweep or repeat the N6 acceptance.

No new propagation or numerical integration was run during this re-audit.
