# Branch audit

## Final branch vocabulary

The repository’s final public branches use purpose-based names. The old OpenResearch `orx/*` names are retained here only as provenance.

| Historical ref | Final ref | Purpose |
| --- | --- | --- |
| `master` | `main` | Public README, report, notebook, metadata, and release surface |
| `orx/frozen-judged-d-10-baseline` | `baseline/judged-d10` | Earlier judged baseline and regression control |
| `orx/exact-theorem-contracts-and-proof-audit` | `research/exact-theorem-contracts` | Source contracts and proof-side rate audit |
| `orx/multi-axis-stochastic-rate-scaling` | `research/multi-axis-rate-scaling` | Multi-axis stochastic scaling and measured assumptions |
| `orx/cumulative-theorem-evidence-suite` | `research/cumulative-evidence` | Combined proof/empirical fail-closed suite |
| `orx/durable-cumulative-evidence-pack` | `research/durable-evidence` | Hash-pinned durable evidence pack |
| `orx/publication-and-protected-space-candidate` | `release/space-candidate` | Historical additive Space publication candidate |

Expected final branch count: **7**. The default branch is `main`.

## Branch responsibilities

The research branches are historical experiment checkpoints, not competing implementations. Each branch records one stage of the evidence construction. The release branch contains the protected Space candidate and publication metadata. The `main` branch is the canonical reader-facing surface and points to the authoritative committed verdict.

## Identity policy

All reachable commits are normalized to:

```text
MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>
```

This repository is maintained under the GitHub organization/user `MachineLearning-Nerd`. The paper authors are credited in the citation and thank-you note; they are not represented as commit authors.

## Cleanup policy

The final remote must not retain the historical `master` or `orx/*` branch refs. Commit history is preserved; only public ref names and commit attribution are normalized for this collection.
