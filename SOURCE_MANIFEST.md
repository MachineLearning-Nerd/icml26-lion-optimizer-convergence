# Source manifest

## Paper

- Title: *Convergence Analysis of the Lion Optimizer in Centralized and Distributed Settings*
- Authors: Wei Jiang; Lijun Zhang
- arXiv: [2508.12327](https://arxiv.org/abs/2508.12327)
- HTML source: [arxiv.org/html/2508.12327](https://arxiv.org/html/2508.12327)
- OpenReview: [32NvV5zixD](https://openreview.net/forum?id=32NvV5zixD)
- Audited version: arXiv v1, submitted 2025-08-17
- Source archive URL: `https://export.arxiv.org/e-print/2508.12327`
- Local source SHA-256: `cca5c0649acd36faff8eb63857d25811b009c6ad9ffa4b8810ae65e27b625688`

## The paper’s setup

The paper analyzes Lion and variants in centralized, variance-reduced, distributed, and sign-compressed settings. Its main quantity is the time-average expected `\ell_1` gradient norm. The local source audit records the assumptions and schedules used for each claim; it does not silently replace them with final-loss or proxy metrics.

The audited assumptions include smoothness, average smoothness where required, unbiased bounded stochastic noise, lower bounded objectives, and the stated initial-condition and horizon domains. Exact source anchors are preserved in each claim directory under [`.openresearch/artifacts/`](.openresearch/artifacts/).

## Source-to-code map

| Paper material | Local evidence |
| --- | --- |
| Theorems 1–4: centralized and distributed rates | `.openresearch/artifacts/claim_1/` through `claim_4/`; `repro/src/proof_audit.py`; `repro/src/empirical_scaling.py` |
| Theorem 5: sign-compressed rates | `.openresearch/artifacts/claim_5/`; `repro/src/theorem5_counterexample.py`; `repro/src/check_theorem5_counterexample.py` |
| Theorems 6–7 / local anchors `thm7` and `thm8`: bidirectional compression | `.openresearch/artifacts/claim_6/`; `repro/src/proof_audit.py`; `.openresearch/artifacts/claim_6/raw_counterexample.json` |
| Overall verdict contract | `.openresearch/artifacts/final_verdict.json`; `repro/src/committed_evidence_check.py`; `repro/src/release_validation.py` |

## Version and interpretation policy

The verdicts in this repository are tied to arXiv v1. If a later paper version changes a theorem statement, assumption, norm, or schedule, it needs a new source audit. The Claim 5 result is specifically about the displayed theorem contract missing `\|x_1\|_\infty \le \eta`; the Claim 6 result is specifically about the displayed `\ell_1` rate versus the source’s `\ell_2` derivation.
