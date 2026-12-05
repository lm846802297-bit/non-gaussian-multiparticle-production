# Phase VII K=5, Nmax=8 acceptance archive

This archive records the K=5,Nmax=8 full CTP acceptance and the high-cutoff convergence comparison against the archived K=5,Nmax=6 and K=5,Nmax=7 results.

- `REPORT.md`: scientific result and acceptance disposition.
- `N8_ACCEPTANCE_PLAN.md`: predeclared numerical acceptance criteria.
- `RUN_MANIFEST.json`: parameters, run commands, runtime, source identities, and numerical summary.
- `SHA256SUMS.txt`: checksums for all archive files except this checksum file.
- `SHA256SUMS-sources.txt`: exact source and input fingerprints.
- `source/`: exact CF4, DOP853, vector-bridge, operator, and test source files used.
- `inputs/`: pinned N6 and N7 comparison data, N6 report/manifest, and N5 forward result.
- `results/`: native N8 JSON outputs and losslessly deflated CF4 state checkpoints.
- `provenance/`: original Phase VII archive, configuration, and prior 13/13 test replay.
- `logs/`: unmodified execution and analysis logs.

Re-run the N8 analysis from the archive root with `python3 analyze_n8_acceptance.py` after installing the recorded Python, NumPy, and SciPy versions.