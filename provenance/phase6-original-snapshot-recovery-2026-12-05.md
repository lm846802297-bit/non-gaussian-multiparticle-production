# Phase VI original snapshot restoration

Date: 2026-12-05
Branch: `validation/ctp-all-branch-sd-source`

## Exact-byte restoration

The original Phase-VI Library snapshot was restored to the repository tree using its original text bytes. For each of the 18 restored files (17 unique run files plus the original SHA-256 list), the Git blob SHA-1 created from the Library text matched the local `git hash-object` value exactly.

The original SHA-256 list has 20 lines, including a duplicate `summary.json` entry. Of its 19 unique paths, 17 are available and match their original SHA-256 values. Two supplementary outputs remain unavailable:

- `results/phase6-ctp-sd-001/all16-n8-hhalf.json` — expected SHA-256 `522cb9f0089baf255bd22a444465edcabcd063c739af20442a8a8e5e65223b0d`
- `results/phase6-ctp-sd-001/quick-n6.json` — expected SHA-256 `98f6d8f049b6a24aca27107cb20f0bf454d57a2e13fdfd9457379a69bd62709f`

The original `SHA256SUMS.txt` is preserved unchanged. `SHA256SUMS.recovered.txt` lists the 17 unique files that were recovered and SHA-256 verified.

## Independent test replay

The exact recovered Phase-IV, Phase-V, and Phase-VI source/test/data snapshots were assembled in a clean local replay directory. The combined regression suite was rerun:

```text
python3 -m unittest discover -s tests -v
```

Result: **20 tests passed, 0 failed**.

This was a regression-test replay only. No Hamiltonian evolution, numerical integration, or scientific result was recomputed.

The verification environment is recorded in `provenance/phase6-independent-test-environment-2026-12-05.txt`; the complete stdout is in `provenance/phase6-independent-test-replay-2026-12-05.txt`.

## Scientific disposition

The archived numerical values and original run manifest remain unchanged. The Phase-VI all-16 CTP residual and finite-cutoff scan are validated at their recorded finite regulators. The momentum-cutoff sequence remains nonmonotonic; no continuum or infinite-volume limit is claimed. The two unavailable supplementary files remain explicitly pending and are not part of the 20-test regression suite.
