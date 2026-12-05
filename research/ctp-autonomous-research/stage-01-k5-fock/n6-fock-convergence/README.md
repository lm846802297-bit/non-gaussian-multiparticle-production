# Phase VII K=5, Nmax=6 acceptance archive

This archive records the missing K=5,Nmax=6 Fock point and its comparisons with the existing K=5,Nmax=5 and K=5,Nmax=7 results.

- `REPORT.md`: scientific result and acceptance disposition.
- `N6_ACCEPTANCE_PLAN.md`: predeclared numerical acceptance criteria.
- `RUN_MANIFEST.json`: parameters, run commands, runtime, source identities, and numerical summary.
- `SHA256SUMS.txt`: checksums for all archive files except this checksum file.
- `SHA256SUMS-sources.txt`: exact source and input fingerprints.
- `source/`: exact CF4, DOP853, vector-bridge, and operator source files used.
- `inputs/`: pinned N5 and N7 comparison data; no baseline was recomputed.
- `results/`: native N6 JSON outputs and CF4 state checkpoints.
- `logs/`: unmodified execution and analysis logs.
- `provenance/original/`: original Phase VII archive, configuration, and prior 13/13 test replay.

Re-run the N6 analysis from the archive root with `python3 analyze_n6_acceptance.py` after installing the recorded Python, NumPy, and SciPy versions.