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

**Open before acceptance at the N6 standard:** independent seven signed primitive moments for every branch: M33, M31_01,
M31_02, M31_03, F2_23, F2_13, and F2_12 (the existing N7 CF4 files retain
the three M31*F2 products, not the separate factors); independent all-branch CF4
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

Reuse the N6-validated numerical procedures and acceptance thresholds, parameterized to K=5,Nmax=7. Keep the exact identity and status of each runner explicit:

1. CF4/Chebyshev propagation for all 16 CTP branches at max steps 0.10 and 0.05, retaining the three time stencils already used in the DOP853 archive.
2. Independent DOP853 evaluation of all seven signed primitive moments for all 16 branches (M33, M31_01, M31_02, M31_03, F2_23, F2_13, and F2_12), compared before forming cancellation-sensitive connected quantities.
3. N7 single-vector versus block-prefix bridge, with the same state and moment checks as the N6 acceptance.
4. DOP853 shifted F4c samples at t1±h so the second derivative can be reconstructed independently from raw correlators, rather than relying only on the archived residual.

The N6 acceptance branch contains three reusable components. Their roles and provenance are distinct: `gate_cf4.py` is explicitly a reconstructed Phase-VII-compatible CF4/Chebyshev adapter (not the original recovered runner); it evaluates all 16 CTP labels and supports `--K`, `--N`, and `--steps`. `direct_moments.py` independently propagates chronological insertion paths with DOP853 and evaluates the seven signed primitive moments for all 16 labels. `verify_vector_mode.py` replays the single-vector prefix path against the saved CF4 checkpoint and checks state and moment differences below 1e-12. Reuse these exact pinned files and the N6-validated procedures; do not regenerate the N7 DOP853 sweep or repeat N6 acceptance.

No new propagation or numerical integration was run during this re-audit.


### N6 acceptance criteria reused verbatim at N7

The N6 acceptance audit was read directly from `n6-acceptance/audit/gate_validation.json` and `n6-acceptance/direct/direct-validation.json`. The N7 gate will reuse these criteria without tightening them:

1. **Fixed-cutoff cross-method checks:** relative error strictly below `1e-3` for F4c and the connected composite source in CF4-fine vs DOP853, CF4-fine vs independent direct, independent direct vs DOP853, and the final CF4 refinement.
2. **Independent signed moments:** 16 CTP labels and seven raw moments per label. Preserve separate `M33,M31_01,M31_02,M31_03,F2_23,F2_13,F2_12` before forming cancellation-sensitive connected quantities.
3. **Branch identities:** verify conjugation and latest-time relations for all seven primitive moments and the derived `F4c`, `M33`, and connected source.
4. **Algebraic reconstruction:** require exact reconstruction of `F4`, raw products, and the connected source from the archived direct-run decomposition.
5. **Single-vector bridge:** retain the N6 vector-vs-block state and moment assertions, each with absolute error below `1e-12`.

The N6 audit explicitly does not impose a physical pass threshold on the analytic or finite-stencil SD residual, observed finite-difference order, or Fock-cutoff displacement. Those quantities remain reported diagnostics and are not converted into new N7 pass/fail gates.

### Execution commands once the exact pinned inputs are materialized locally

Run from the repository root. The source files must first be SHA-256 hashed and checked against the GitHub blobs recorded in the source manifest.

```sh
export OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1
export PYTHONPATH="$PWD/src:$PWD/research/ctp-autonomous-research/stage-01-k5-fock/phase7-reconciled/src"
mkdir -p results/n7-acceptance

python research/ctp-autonomous-research/stage-01-k5-fock/n6-acceptance/cf4/gate_cf4.py \
  --K 5 --N 7 --steps 0.1 0.05 \
  --baseline research/ctp-autonomous-research/stage-01-k5-fock/results/k5-n7.json \
  --checkpoints \
  --output results/n7-acceptance/cf4-k5-n7.json

python research/ctp-autonomous-research/stage-01-k5-fock/n6-acceptance/direct/direct_moments.py \
  results/n7-acceptance/direct-k5-n7.json \
  --K 5 --N 7 --rtol 2e-10 --atol 2e-12 --max-step 0.1 \
  --archived research/ctp-autonomous-research/stage-01-k5-fock/results/k5-n7.json

python research/ctp-autonomous-research/stage-01-k5-fock/n6-acceptance/cf4/verify_vector_mode.py \
  results/n7-acceptance/cf4-k5-n7.json \
  results/n7-acceptance/k5-n7-cf4-dt0.1-states.npz \
  results/n7-acceptance/vector-bridge-dt0.1.json

python research/ctp-autonomous-research/stage-01-k5-fock/n6-acceptance/cf4/verify_vector_mode.py \
  results/n7-acceptance/cf4-k5-n7.json \
  results/n7-acceptance/k5-n7-cf4-dt0.05-states.npz \
  results/n7-acceptance/vector-bridge-dt0.05.json
```

The direct runner's `run(..., events=...)` interface is used for the shifted DOP853 samples. For each archived `h`, run the six event configurations with event 0 at `1±h`, keeping the other three events fixed. Extract the 16 branchwise `F4c) values from each output. The direct runner evaluates the seven raw moments as well, so the shifted data retain the same independent insertion-path provenance. The central `F4c) values come from the existing archived N7 DOP853 record. Together these values independently reconstruct the second derivative for each branch; the archived residual alone is not used as a substitute.

Example wrapper (save as `results/n7-acceptance/run_shifted_dop853.py` after the pinned direct runner is available):

```python
import json
from pathlib import Path
from direct_moments import run, EVENTS

outdir = Path("results/n7-acceptance/shifted-dop853")
outdir.mkdir(parents=True, exist_ok=True)
for h in (0.00625, 0.003125, 0.0015625):
    for sign in (-1, 1):
        events = ((1.0 + sign*h, 0.0), *EVENTS[1:])
        result = run(K=5, N=7, events=events,
                     rtol=2e-10, atol=2e-12, max_step=0.1)
        record = {
            "K": result["K"], "Nmax": result["Nmax"],
            "events": result["events"], "h": h, "sign": sign,
            "F4c_by_branch": {
                label: component["F4c"]
                for label, component in result["components"].items()
            },
            "runner_sha256": result["runner_sha256"],
            "operator_sha256": result["operator_sha256"],
            "runtime": result["runtime"],
        }
        path = outdir / f"f4c-shift-h{h:g}-{sign:+d}.json"
        path.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
```

The wrapper is a planned driver; it has not been run in this environment.

The commands above are the planned execution recipe, not a record of completed N7 acceptance. No N7 calculation was run while preparing this criteria note.


### Primitive-moment ordering correction

The N6 direct-runner source and its archived `direct-validation.json` define the seven primitive moments in the order `M33`, `M31:01`, `M31:02`, `M31:03`, `F2:23`, `F2:13`, `F2:12`. This is the convention used for N7 as well. The earlier shorthand that listed four M31 terms was incorrect and has been corrected above. The N6 validation record confirms 16 CTP labels and seven raw moments per label.


### ChatGPT Linux workspace audit — 2026-12-05

The current Linux workspace was inspected before any new propagation. The original Phase-VII archive is already extracted at `/mnt/data/phase7-full-extract`.

Exact local source matches:
- `phase7_fast_ops.py`: SHA-256 `0daf7573ae92d7f16db3f50ae6f6720c4ed399a870eaaa9b6a37c9a6307bb4c8`, matching the Phase-VII source manifest.
- `phase7_batched_ctp.py`: SHA-256 `556131a16e55d1af80d3e2b9b345d50a84c910a97133c6c594df21b83409ee91`, matching the Phase-VII source manifest.
- `phase7_forward_batched.py`: SHA-256 `c97a228745da7613ef95b5c6f585dd7f4d3fb29fb1161c9c0ee9c2b7e2ab558d`, matching the Phase-VII source manifest.

Files still missing locally for the N7 acceptance run:
- the exact current `src/sd_residual.py` (required Git blob `29139f6f8a35d3d874c401d240318ed2c8cadc40`; SHA-256 `07271361d953af17b2973ee3fd26b6dd637ae84da401b9bcea92a0e4dc8c4bef));
- `gate_cf4.py` (Git blob `f24274db6dd012cb2850ff963ef0aee983556948`);
- `direct_moments.py` (Git blob `43d5ec3a6c9f069fc7e33884e0743c2cbcd96b07`);
- `verify_vector_mode.py` (Git blob `77574e300c84261d26d1e0120920e62a8a8dedf8`);
- the exact archived `k5-n7.json` (Git blob `67db2603f65fdc0fdb3cc3be922a0a6e06cf5c35`).

A similarly named local `src__sd_residual.py` is present, but its SHA-256 is `dc338ca5b07d50cd1328f02d44eab4be9f0c5966b919ecae1fd8769c4faa0eda`, which is not the pinned Phase-VII source identity. It is not substituted. The local Phase-VI `src__ctp_sd_all_branches.py` also has a different SHA-256 from the Phase-VII pinned CTP module.

No N7 propagation was started. This avoids producing a numerically plausible output tied to the wrong operator source. The exact CF4/direct/bridge runners and the original N7 baseline JSON are still retrievable from the validation branch; only their byte-preserving transfer into the Linux working tree is outstanding.


### GitHub retrieval audit — 2026-12-05

All five requested files have now been fetched directly from the connected GitHub repository. Their returned Git Blob SHA-1 values exactly match the pinned identities:

| File | Expected Git Blob SHA-1 | Retrieved Git Blob SHA-1 |
|---|---|---|
| `src/sd_residual.py` | `29139f6f8a35d3d874c401d240318ed2c8cadc40` | exact match |
| `gate_cf4.py` | `f24274db6dd012cb2850ff963ef0aee983556948` | exact match |
| `direct_moments.py` | `43d5ec3a6c9f069fc7e33884e0743c2cbcd96b07` | exact match |
| `verify_vector_mode.py` | `77574e300c84261d26d1e0120920e62a8a8dedf8` | exact match |
| `k5-n7.json` | `67db2603f65fdc0fdb3cc3be922a0a6e06cf5c35` | exact match |

The GitHub connector returned all five original file payloads and verified the exact repository blob identities. The ChatGPT Linux container remains unable to access GitHub directly, and the available connector-to-container materialization path did not accept the Page staging reference. Thus these files are verified as retrieved from GitHub but are not yet present in the Linux working tree. The exact local source SHA-256 checks and the N7 run remain pending until byte transfer into the container is available.

The exact N7 DOP853 baseline has been inspected remotely: K=5, Nmax=7, basis dimension 31,824, V nonzeros 1,265,396; three stencils (0.00625, 0.003125, 0.0015625), 16 branches per stencil. The maximum relative SD residuals are 4.1559e-5, 1.0674e-5, and 3.2980e-6, respectively. This baseline is already archived and will be reused.

No N7 propagation or numerical integration was run during this retrieval audit.
