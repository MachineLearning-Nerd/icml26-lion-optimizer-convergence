# Status

## Current result

This repository is an independent audit of arXiv `2508.12327v1`, OpenReview `32NvV5zixD`.

| Area | Status |
| --- | --- |
| Evidence pack integrity | PASSED |
| Claims 1–4 | VERIFIED_SCOPED |
| Claim 5 | FALSIFIED_AS_WRITTEN — missing initial-condition contract |
| Claim 6 | FALSIFIED_AS_WRITTEN — stated `\ell_1` rate is not supported by the source derivation |
| Overall | MIXED_RESULTS |
| Earlier external judge | 6/12 on the `d=10` baseline |
| New external judge score | Pending; no increase claimed |

## What is actually verified

Claims 1–4 each have a source-contract audit, exact rate substitution, empirical scaling over the documented grid, measured assumptions, independent checkers, and negative controls. These checks support the claims within the audited source and finite evidence scope. They do not constitute a new proof of the universal theorems.

## What is falsified

- Claim 5’s displayed theorem does not list `\|x_1\|_\infty \le \eta`, but Appendix F relies on it. The exact periodic fixed point in `repro/src/theorem5_counterexample.py` satisfies every listed assumption while keeping the average `\ell_1` gradient at 1 and sending both displayed right-hand sides to zero.
- Claim 6 states an `\ell_1` rate while the relevant source derivation is `\ell_2`. The family in the Claim 6 source audit uses `d=T^6` and makes the lower-bound/claimed-rate ratio grow as `T^(1/4)`.

The repaired versions—Theorem 5 with the omitted condition and a correctly normed Claim 6 statement—are open questions here.

## Reproduction status

The committed evidence was produced under Python `3.12.11`, NumPy `2.3.1`, macOS arm64, and 8 logical CPU cores. The exact command recorded in every claim artifact is:

```bash
uv run --frozen python repro/src/verify_lion.py
```

For a cheap, fail-closed integrity check use:

```bash
uv run --frozen python repro/src/committed_evidence_check.py
```
