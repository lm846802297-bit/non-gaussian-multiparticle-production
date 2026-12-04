# Research Status

Last updated: 2026-12-05

## Current phase

Phase IV/V results are archived in main. A 2026-12-05 byte-level audit found source, test, environment, and raw-result hashes that do not match the current committed files. Phase VI all-CTP and Phase VI-A cutoff validation remain in Draft PRs #6 and #7 with the same class of provenance mismatch. Phase VII PR #8 has an incomplete repository archive. The immediate task is provenance recovery or a source-pinned rerun.

## Completed

- Phase I: lowest-order Keldysh cut derivation and finite-volume perturbative benchmark.
- Phase II: exact two- and connected four-point Schwinger-Dyson hierarchy; finite-volume all-orders-in-projected-Hamiltonian dynamics; selected equal-time and unequal-time correlators.
- Phase III: all 16 CTP branch assignments for four selected spacetime configurations; Fock-cutoff convergence and CTP identities.
- Phase IV: projected normal-ordered six-field composite source and connected four-point SD residual for one reference configuration.
- Phase IV extension: repeated the all-forward SD residual at four noncoincident spacetime configurations, checked spatial translation invariance, and refined time stencil and Fock cutoff.

## Phase IV multi-configuration results — historical values, provenance hold

Parameters: m=1, L=20, Kcut=1, lambda0=0.1, T=1, Nmax=8, h=0.003125, a=0.1; DOP853 with rtol=2e-9 and atol=2e-11.

- Archived A reference value: relative SD residual 6.12712e-6.
- Archived B spatial-translation value: 6.13134e-6.
- Archived C changed-time-separation value: 6.10741e-6.
- Archived D earlier-pulse value: 5.37600e-6.
- Translation invariance: relative differences in F4c, M33, and connected source below 2.1e-13.
- Halving h from 0.003125 to 0.0015625 reduces the reference residual to 1.89285e-6.
- Increasing Nmax from 8 to 10 changes F4c, M33, and source by less than 3e-9 relative.
- The archived test log reports five multi-configuration tests passed; the exact test-source hash does not match the current Git file.

## Provenance integrity status — 2026-12-05

The Phase-IV single-configuration and multi-configuration run manifests and external checksum files are internally consistent, but their recorded hashes do not match the current Git blob contents for the source, tests, environment records, and representative raw outputs. The Phase-VI PR #6 and Phase-VI-A PR #7 archives have mismatches in source, tests, environment, run manifests, and raw outputs. PR #7 also has a stale empty-file test-output hash. Phase-VII PR #8 lacks its referenced source files, tests, raw outputs, run manifest, and SHA256 manifest.

The exact run-time source/test/environment snapshots matching the recorded hashes are not present in the currently committed file history. Existing numerical outputs and historical test logs are preserved unchanged. Their source-to-result byte-level linkage is **pending recovery**. See [Phase IV / Phase VI Provenance Integrity Audit](provenance/PHASE4_PHASE6_INTEGRITY_AUDIT_2026-12-05.md).

Do not replace old hashes with hashes of current files. Restore the exact run-time snapshots or create a new immutable, source-pinned run and regenerate the run manifest and checksums together. PR #6 and PR #7 remain Draft / unmerged until their source-to-result provenance is recovered. PR #8 remains Draft until its full source/test/native-output archive is committed.

## Remaining work

- Recover the exact Phase-IV source/test/environment snapshots or perform a new source-pinned Phase-IV run before treating the archived residuals as byte-aligned reproductions.
- Recover or rerun the Phase-VI and Phase-VI-A calculations on exact source-pinned revisions before merging PRs #6 and #7.
- Complete the Phase-VII source, test, native-output, run-manifest, and checksum archive before merging PR #8.
- Repeat the six-field source and SD-residual test for additional CTP contour assignments.
- Increase momentum-mode cutoff and assess Kcut convergence; current Phase-IV calculations use Kcut=1.
- Extend from selected configurations to a structured four-coordinate spacetime grid.
- Derive and compare controlled six-point closures (2PI/Bethe-Salpeter versus 4PI) against the finite-Hilbert reference.
- Complete continuum and infinite-volume extrapolations before making continuum-QFT claims.

## Scientific status

The main branch contains finite-volume, finite-mode all-forward SD results at four noncoincident configurations. Their numerical values remain archived as historical diagnostics while source-to-result hash linkage is pending recovery. The full all-16-CTP validation and larger momentum-cutoff scan remain in Draft PRs. Momentum-cutoff convergence and continuum/infinite-volume extrapolation remain open.