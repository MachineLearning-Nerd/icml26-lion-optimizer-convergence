# ICML 2026 reproduction: Lion optimizer convergence

[![Open in marimo](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/MachineLearning-Nerd/icml26-lion-optimizer-convergence/blob/main/notebooks/lion_claims.py)

This repository audits *Convergence Analysis of the Lion Optimizer in Centralized and Distributed Settings* by Wei Jiang and Lijun Zhang. It checks the paper’s six scored convergence claims against their stated theorem quantities, assumptions, schedules, source statements, and explicit counterexamples.

## Paper and status

- Paper: [arXiv:2508.12327](https://arxiv.org/abs/2508.12327) · [HTML source](https://arxiv.org/html/2508.12327)
- OpenReview: [32NvV5zixD](https://openreview.net/forum?id=32NvV5zixD)
- Authors: Wei Jiang and Lijun Zhang
- Source audited: arXiv v1, SHA-256 `cca5c0649acd36faff8eb63857d25811b009c6ad9ffa4b8810ae65e27b625688`
- Evidence status: **MIXED_RESULTS** — Claims 1–4 are verified within the finite/source-audit scope; Claims 5–6 are falsified as written.
- Evidence release gate: **PASSED**. Strict universal paper-claim gate: **NOT_READY**.
- Historical judged result: **6/12** on the earlier `d=10` baseline. No score increase is claimed; an external rejudgment is pending.

The evidence is theorem-faithful synthetic and analytic evidence, not a deep-learning application benchmark. It does not establish downstream model quality.

## Claim-by-claim evidence

The measured quantity is the paper’s time-average true-gradient norm,

\[
\frac{1}{T}\sum_{t=1}^{T}\mathbb{E}\left[\|\nabla f(x_t)\|_1\right].
\]

| Claim | Paper statement | How the result is produced | Evidence verdict and limitation |
| --- | --- | --- | --- |
| 1 | Centralized Lion: `O(d^(1/2) T^(-1/4))` | Theorem-source contract audit plus 1,776-row multi-axis stochastic scaling, independent proof/empirical checkers, and negative controls. | **VERIFIED_SCOPED**. Fitted slopes were `-0.288` to `-0.283`; finite scaling does not prove the universal theorem. |
| 2 | STORM/variance-reduced Lion: `O(d^(1/2) T^(-1/3))` | Same two-route audit using the paper’s variance-reduced schedule and measured assumptions. | **VERIFIED_SCOPED**. Fitted slopes were `-0.386` to `-0.379`; finite scaling remains evidence, not a proof. |
| 3 | Distributed Lion: `O(d^(1/2)(nT)^(-1/4))` | Exact rate substitution plus distributed experiments over nodes `n=2,4,8`, dimensions, horizons, and deterministic seeds. | **VERIFIED_SCOPED**. Fitted slopes were `-0.265` to `-0.254`; only the tested theorem contract and grid are covered. |
| 4 | Distributed variance-reduced Lion: `O(d^(1/2)(nT)^(-1/3))` | Exact contract audit plus distributed variance-reduced scaling and assumption diagnostics. | **VERIFIED_SCOPED**. Fitted slopes were `-0.457` to `-0.370`; no claim is made about neural-network training. |
| 5 | Sign-compressed Lion: two rates with a `d n^(-1/2)` floor. | An exact deterministic periodic fixed-point family and an independent checker test every listed Theorem 5 assumption. | **FALSIFIED_AS_WRITTEN**. The theorem omits `\|x_1\|_\infty \le \eta`, although Appendix F uses it. Adding that missing condition may repair the statement; this repository does not prove the repaired theorem. |
| 6 | Bidirectional variance-reduced sign compression: `O(d^(1/4)T^(-1/4))` in `\ell_1`. | A dimension-growing periodic family with `d=T^6`, plus an independent proof checker and negative control. | **FALSIFIED_AS_WRITTEN**. The source derives an `\ell_2` bound but states an `\ell_1` rate; the counterexample ratio grows as `T^(1/4)`. A weaker `\ell_2` statement remains open. |

Authoritative machine-readable results are in [`final_verdict.json`](.openresearch/artifacts/final_verdict.json) and the per-claim directories under [`.openresearch/artifacts/`](.openresearch/artifacts/). The root [`outputs/verdict.json`](outputs/verdict.json) is retained as a historical compatibility output and is not the release verdict.

## Reproduce and verify

```bash
uv sync --frozen

# Cheap integrity check for the committed evidence pack.
uv run --frozen python repro/src/committed_evidence_check.py

# Validate the additive release candidate.
uv run --frozen python repro/src/release_validation.py

# Historical full experiment entrypoint; regenerates the original regression surface.
uv run --frozen python repro/src/verify_lion.py
```

The locked environment is Python `3.12.11` with NumPy `2.3.1`. The completed campaign used one local Apple CPU with 8 logical CPUs, no GPU, and no Hugging Face CPU upgrade. See [`outputs/README.md`](outputs/README.md) before interpreting generated root outputs.

## Branch guide

The final branch names describe the work rather than the original OpenResearch experiment identifiers.

| Final branch | Purpose | Evidence/status |
| --- | --- | --- |
| [`main`](https://github.com/MachineLearning-Nerd/icml26-lion-optimizer-convergence/tree/main) | Public documentation and release surface | This README, report, source manifest, gate metadata, notebook, and release candidate. |
| [`baseline/judged-d10`](https://github.com/MachineLearning-Nerd/icml26-lion-optimizer-convergence/tree/baseline/judged-d10) | Frozen reproduction of the earlier judged `d=10` checks | Historical regression control; explains the original 6/12 result. |
| [`research/exact-theorem-contracts`](https://github.com/MachineLearning-Nerd/icml26-lion-optimizer-convergence/tree/research/exact-theorem-contracts) | Source-anchor, assumption, schedule, and rate audit | Produces the exact proof-side contracts and the Claim 5/6 audit inputs. |
| [`research/multi-axis-rate-scaling`](https://github.com/MachineLearning-Nerd/icml26-lion-optimizer-convergence/tree/research/multi-axis-rate-scaling) | Multi-axis stochastic scaling | Produces the 1,776 raw rows, fitted exponents, and measured assumption diagnostics. |
| [`research/cumulative-evidence`](https://github.com/MachineLearning-Nerd/icml26-lion-optimizer-convergence/tree/research/cumulative-evidence) | Combine proof and empirical routes | Fails closed unless all required routes, negative controls, and verdict contracts pass. |
| [`research/durable-evidence`](https://github.com/MachineLearning-Nerd/icml26-lion-optimizer-convergence/tree/research/durable-evidence) | Persist hashes and cumulative evidence | Durable evidence pack used by the final release audit. |
| [`release/space-candidate`](https://github.com/MachineLearning-Nerd/icml26-lion-optimizer-convergence/tree/release/space-candidate) | Historical protected Space publication candidate | Retains the additive Space package and its awaiting-judge metadata. |

The old `orx/*` and `master` names are documented in [`BRANCH_AUDIT.md`](BRANCH_AUDIT.md) for provenance only. They are not part of the final public branch vocabulary.

## Repository map

- [`repro/src/`](repro/src/) — Lion implementation, source-contract audit, scaling experiment, exact counterexamples, and integrity checks.
- [`.openresearch/artifacts/`](.openresearch/artifacts/) — immutable per-claim methods, source audits, raw results, checker outputs, limitations, and verdicts.
- [`reports/lion-convergence-2026-07-23/`](reports/lion-convergence-2026-07-23/) — technical report, figures, and command provenance.
- [`notebooks/lion_claims.py`](notebooks/lion_claims.py) — self-contained marimo reading surface; it displays committed evidence and does not rerun the campaign when opened.
- [`release/`](release/) — additive Space candidate manifests and validation tooling.
- [`.trackio/logbook/`](.trackio/logbook/) — experiment narrative, updated to match the authoritative verdict vector.

## Citation

```bibtex
@article{jiang2025lion,
  title   = {Convergence Analysis of the Lion Optimizer in Centralized and Distributed Settings},
  author  = {Jiang, Wei and Zhang, Lijun},
  journal = {arXiv preprint arXiv:2508.12327},
  year    = {2025},
  url     = {https://arxiv.org/abs/2508.12327}
}
```

## Thank you

Thank you to Wei Jiang and Lijun Zhang for making the Lion convergence claims, assumptions, schedules, and proof structure available for independent study. This repository is an independent reproduction audit and is not affiliated with or endorsed by the paper’s authors.
