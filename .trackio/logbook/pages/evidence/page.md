# Evidence

---
<!-- trackio-cell
{"type": "markdown", "id": "cell_ce1f7396ee0f", "created_at": "2026-07-21T15:14:44+00:00", "title": "Evidence and verdict provenance"}
-->
## Evidence and verdict provenance

The original logbook output recorded a six-claim `d=10` toy regression. That output remains in [`outputs/`](https://github.com/MachineLearning-Nerd/icml26-lion-optimizer-convergence/tree/main/outputs) as historical compatibility data; its `6/6` line is not the current paper-claim verdict.

The authoritative release evidence is the committed pack under [`.openresearch/artifacts/`](https://github.com/MachineLearning-Nerd/icml26-lion-optimizer-convergence/tree/main/.openresearch/artifacts):

| Evidence route | What it checks |
| --- | --- |
| Source-contract audit | The paper’s anchors, norms, assumptions, schedules, and rate substitutions |
| Empirical scaling | 1,776 raw rows over 102 configurations, fitted exponents, and measured assumptions for Claims 1–5 |
| Exact counterexamples | Theorem 5’s omitted initial-condition contract and Claim 6’s `ell_1`/`ell_2` mismatch |
| Independent checkers | Re-grouping, counterexample, and proof-side checks |
| Negative controls | Deliberately corrupted evidence must fail closed |

The final vector is `VERIFIED, VERIFIED, VERIFIED, VERIFIED, FALSIFIED, FALSIFIED`. Run the cheap integrity check with:

```bash
uv run --frozen python repro/src/committed_evidence_check.py
```
