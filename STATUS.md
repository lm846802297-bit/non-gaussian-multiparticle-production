# Research Status

Last updated: 2026-12-05

## Current phase

Phase IV, Phase V, Phase VI core, and Phase VI-A execution snapshots have been recovered from the original Library raw files and checked against their recorded SHA-256 values. A byte-preserving Git archive transfer remains pending. Phase VI has two supplementary raw outputs still unlocated; Phase VII PR #8 has an incomplete source/test/native-output archive. No recovered calculation requires rerunning.

## Completed

- Phase I: lowest-order Keldysh cut derivation and finite-volume perturbative benchmark.
- Phase II: exact two- and connected four-point Schwinger-Dyson hierarchy; finite-volume all-orders-in-projected-Hamiltonian dynamics; selected equal-time and unequal-time correlators.
- Phase III: all 16 CTP branch assignments for four selected spacetime configurations; Fock-cutoff convergence and CTP identities.
- Phase IV: projected normal-ordered six-field composite source and connected four-point SD residual for one reference configuration.
- Phase IV extension: repeated the all-forward SD residual at four noncoincident spacetime configurations, checked spatial translation invariance, and refined time stencil and Fock cutoff.

## Phase IV multi-configuration results — original Library provenance recovered

Parameters: m=1, L=20, Kcut=1, lambda0=0.1, T=1, Nmax=8, h=0.003125, a=0.1; DOP853 with rtol=2e-9 and atol=2e-11.

- Archived A reference value: relative SD residual 6.12712e-6.
- Archived B spatial-translation value: 6.13134e-6.
- Archived C changed-time-separation value: 6.10741e-6.
- Archived D earlier-pulse value: 5.37600e-6.
- Translation invariance: relative differences in F4c, M33, and connected source below 2.1e-13.
- Halving h from 0.003125 to 0.0015625 reduces the reference residual to 1.89285e-6.
- Increasing Nmax from 8 to 10 changes F4c, M33, and source by less than 3e-9 relative.
- The original test-source SHA-256 and run manifest match the recovered Library snapshots; the original test log reports five multi-configuration tests passed.

## Provenance recovery status — 2026-12-05

The original Library raw-file snapshots have now been recovered and checked against the historical run manifests and SHA-256 lists:

| Run | Verified archive status | Remaining item |
|---|---|---|
| Phase-IV initial composite-source diagnostic | 21/25 checksum entries match; all computational source, test, environment, manifest, configuration and native outputs match | Four generated Python bytecode cache files |
| Phase-IV high-precision SD | 19/20 entries match; all computational inputs and numerical outputs match | One theory-note revision |
| Phase-IV multi-configuration SD | 12/13 entries match; all computational inputs and numerical outputs match | One theory-note revision |
| Phase-V multi-configuration SD | 18/18 entries match | None |
| Phase-VI all-16-CTP | Source, tests, environment, manifest, Phase-IV dependency, test log and primary outputs match | Two supplementary raw outputs: `all16-n8-hhalf.json`, `quick-n6.json` |
| Phase-VI-A K/Fock extension | All 28 final checksum entries match | Duplicate run-manifest entry in final checksum list |

The earlier Git-blob mismatch audit correctly identified that current main-branch files differed from the original execution snapshots. The original snapshots are now recovered in Library and their hashes verified. See [Phase IV–VI recovery results](provenance/PHASE4_PHASE6_RECOVERY_RESULTS_2026-12-05.md).

**Git archive integration remains pending.** A trial write through the Files text-read projection failed post-write SHA-256 verification. The text-projected copies were excluded from the clean recovery PR. The original Library raw files remain the canonical recovered bytes. Do not replace historical hashes or claim those files have been copied byte-exactly into Git.

PR #6 remains Draft pending the two supplementary Phase-VI outputs or an explicit disposition. PR #7's own Phase-VI-A computational provenance is recovered but it remains stacked on PR #6. PR #8 remains Draft until its referenced source files, tests, native outputs, run manifest and checksum list are archived.

## Remaining work

- Establish a byte-preserving Git transfer path for the recovered Library raw bundles and verify every post-write SHA-256 before merge.
- Locate the two supplementary Phase-VI files or document their disposition without rerunning the core calculation.
- Recover the exact historical theory-note revisions for the two Phase-IV run manifests; generated `.pyc` files are nonessential derived artifacts.
- Complete the Phase-VII source, test, native-output, run-manifest, and checksum archive before merging PR #8.
- Repeat the six-field source and SD-residual test for additional CTP contour assignments.
- Increase momentum-mode cutoff and assess Kcut convergence; current Phase-IV calculations use Kcut=1.
- Extend from selected configurations to a structured four-coordinate spacetime grid.
- Derive and compare controlled six-point closures (2PI/Bethe-Salpeter versus 4PI) against the finite-Hilbert reference.
- Complete continuum and infinite-volume extrapolations before making continuum-QFT claims.

## Scientific status

The original Phase-IV/V finite-volume computational bundles and the Phase-VI/VI-A core bundles have source-to-result byte-level provenance verified against the original Library snapshots. The raw-byte Git archive is still pending. The Phase-VI momentum-mode scan remains unconverged; the Phase-VII archive is incomplete. Continuum and infinite-volume extrapolations and controlled 2PI/4PI closure comparisons remain open.