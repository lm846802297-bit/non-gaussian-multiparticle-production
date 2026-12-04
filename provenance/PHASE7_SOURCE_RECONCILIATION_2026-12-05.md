# Phase VII source reconciliation status

Date: 2026-12-05
Related PR: #8
Original archive: phase7-cutoff-scan-001.tar.xz
Original archive size: 31,672 bytes
Expected archive SHA-256: e8e720bcb253ddd9bfd657e42a0902226a5a2dbb07a81c3b39560f1bd78a8b87

## Existing repository artifacts

The repository already contains a separate branch, validation/ctp-autonomous-research, with a Phase-VII reconciliation tree:

- research/ctp-autonomous-research/stage-01-k5-fock/phase7-reconciled/
- research/ctp-autonomous-research/stage-01-k5-fock/n6-acceptance/
- research/ctp-autonomous-research/stage-01-k5-fock/n7-archive-audit/

Its RECONCILIATION.md records that the three optimized Phase-VII source modules match the original archive and the source identities listed in PR #8. Those existing source artifacts are the preferred recovery source; no source regeneration or numerical rerun is required.

## Outstanding provenance discrepancy

The reconciliation record identifies a test-file SHA-256 discrepancy: the test file in the recovered archive differs from the test hash recorded in PR #8's phase7-source-manifest.txt (06243d6d1df12efc970aa07391104621aa0c8c1b09e3cd45f7acb7b00035af20).

These two test versions must remain separately identified until the exact archive test file is restored and compared. The existing reconciliation record also documents the archived 13/13 test result. This is a test-source provenance issue, not a reason to rerun the Phase-VII scientific calculations.

## Scientific status retained

PR #8's recorded results remain finite-volume and finite-mode:

- Common-Nmax=5 all-forward scan through K=5 is nonmonotonic.
- K=3 all-16 CTP validation extends through Nmax=7.
- K=4 and K=5 Fock-cutoff checks are recorded.
- K=4 time-stencil refinement is recorded.
- K=5,Nmax=6 and K=4,Nmax=6 all-16 CTP remain pending.
- No continuum or infinite-volume limit is claimed.

The separate n6-acceptance and n7-archive-audit artifacts should be reviewed and reused where they address these pending checks. Do not repeat calculations already present in those records.

## Acceptance gate for PR #8

Keep PR #8 Draft until the exact Phase-VII test file and the complete native-output/source archive are reconciled against the original archive manifest. The three source modules already present in validation/ctp-autonomous-research should be reused. No new calculation is authorized by this provenance update.
