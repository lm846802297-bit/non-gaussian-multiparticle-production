# Phase VI-A original snapshot integration

Date: 2026-12-05

## Byte-preserving recovery

The original final checksum list is preserved unchanged at provenance/phase6a-original-snapshot/SHA256SUMS-final.txt.

- Original list: 28 checksum lines, 27 unique paths.
- Duplicate line: results/phase6-kcut-extension-001/run-manifest.json.
- All 27 unique original file hashes are recovered and pass SHA-256 verification.
- The K4-N5-exploratory.json and K4-N5-matched-loose.json paths have identical original SHA-256 values and identical Git blob content. The exploratory path is restored as a byte-identical alias.
- Three historical files are preserved under provenance/phase6a-original-snapshot to keep current main-branch files intact: STATUS.md, RESEARCH_LOG.md, and the Phase-IV reference source src/sd_residual.py.
- results/phase6-kcut-extension-001/SHA256SUMS.txt is the recovered 27-path manifest with those three explicit path mappings. The original 28-line final list remains preserved separately.
- All restored text-file Git blob SHA-1 values match the local original git hash-object values.

The exact per-file SHA-256 and Git blob SHA-1 values are recorded in provenance/phase6a-original-snapshot/recovery-manifest.json.

## Independent regression replay

The exact Phase-VI-A source and data snapshot was reconstructed in a clean local tree and the six regression tests were rerun:

    python3 tests/test_phase6_extended_scan.py -v
    Ran 6 tests
    OK

The replay output and independent execution environment are stored separately. The replay used ChatGPT Linux, AMD EPYC 9V74 (5 visible vCPUs), Python 3.13.5, NumPy 2.3.5, and SciPy 1.17.0. The original Phase-VI-A run environment remains the Intel Xeon Platinum 8573C snapshot recorded in provenance/phase6-extension-environment.txt.

No Hamiltonian evolution or scientific numerical integration was rerun.

## Scientific disposition

- The matched K=1..4 scan at common Nmax=5 is nonmonotonic.
- K=3 Nmax=5 to 6 Fock refinement is recorded; the h refinement lowers the SD residual from 2.65531e-5 to 7.15760e-6.
- K=4 Nmax=4 is inadequate for the SD residual test. K=4 Nmax=5 improves the residual to about 1.30e-5.
- K=4 Nmax=5 does not pass the time-stencil residual check; K=4 Nmax=6 remains pending.
- No continuum or infinite-volume limit is claimed.
