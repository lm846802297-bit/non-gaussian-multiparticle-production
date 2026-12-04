
## 2026-11-22 — Phase IV multi-configuration SD validation

- Repeated the direct projected six-field-source calculation at four noncoincident all-forward spacetime configurations, holding m=1, L=20, Kcut=1, lambda0=0.1, T=1, Nmax=8 fixed.
- Relative SD residuals: A reference 6.12712e-6; B common spatial translation 6.13134e-6; C changed times/separations 6.10741e-6; D earlier pulse region 5.37600e-6.
- A common spatial translation by 2.3 leaves F4c, M33, and the connected composite source invariant to relative differences below 2.1e-13.
- Halving the time stencil from 0.003125 to 0.0015625 reduces the reference residual to 1.89285e-6.
- Increasing Nmax from 8 to 10 changes the reference F4c, M33, and connected source by less than 3e-9 relative.
- Five dedicated tests pass. The test suite checks residuals across configurations, translation invariance, time-step refinement, Fock-cutoff refinement, and cancellation of the two SD equation terms.
- The result remains Kcut=1 and all-forward only; no continuum or all-contour source validation is claimed.

## 2026-12-05 — Phase IV / Phase VI provenance integrity audit

- Recomputed SHA-256 from the exact committed Git blob contents for the Phase-IV and Phase-VI source, test, environment, run-manifest, and representative raw-result files.
- Found that the Phase-IV run manifests and external checksum files are internally consistent but several recorded source/test/environment/output hashes do not match the current Git files.
- Found the same issue in Phase-VI PR #6: source, test, environment, run-manifest, and raw-output hashes differ from current committed contents; the checksum list repeats the summary entry.
- The Phase-IV source and test paths were first committed in the Phase-IV implementation commit; the current committed files do not match the run-time hashes. The exact byte snapshots used by the archived runs are not identified in the current Git history.
- Preserved all original numerical files and hashes. No hash was rewritten to make the current tree appear to match the old run.
- Phase IV outputs remain historical diagnostics pending source-to-result recovery. Phase VI PR #6 remains Draft / unmerged. A new source-pinned run with a complete manifest is the recovery path if the original snapshots cannot be restored.
- Detailed evidence: [PHASE4_PHASE6_INTEGRITY_AUDIT_2026-12-05.md](provenance/PHASE4_PHASE6_INTEGRITY_AUDIT_2026-12-05.md).


## 2026-12-05 — Phase VI-A / Phase VII backlog review

- Phase VI-A PR #7 was checked against its committed source, test, environment, run manifest, raw outputs, and SHA256 list. Multiple hashes do not match current Git content; its test-output hash describes an empty file while the committed file is 1,037 bytes. PR #7 remains Draft / unmerged.
- Phase VII PR #8 was checked against its claimed archive. It currently contains only a summary, input, environment/source-manifest notes, and theory document; the referenced implementation source files, test file, raw result JSONs, run manifest, and SHA256 list are absent. PR #8 remains Draft / unmerged.
- Both PRs depend on the Phase-VI parent PR #6, which remains under the same provenance hold.
- Detailed hash and file-presence evidence is recorded in [PHASE4_PHASE6_INTEGRITY_AUDIT_2026-12-05.md](provenance/PHASE4_PHASE6_INTEGRITY_AUDIT_2026-12-05.md).
