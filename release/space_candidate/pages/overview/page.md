# Executive summary


---
<!-- trackio-cell
{"type":"markdown","id":"cell_32nv_exec_20260802","created_at":"2026-08-02T22:32:20+00:00","title":"Executive summary","pinned":true,"pinned_at":"2026-08-02T22:32:20+00:00"}
-->
# Convergence Analysis of the Lion Optimizer

This CPU reproduction audits all six generated claims against
[arXiv:2508.12327v1](https://arxiv.org/abs/2508.12327) and the exact source tar
SHA-256 `cca5c0649…625688`. Claims 1–4 retain their multi-axis scaling and exact
rate-substitution evidence. Claim 6 retains its live-judged falsification.

The new result is a full falsification of Claim 5 as written. Theorem 5 omits
`||x1||∞ ≤ eta`, although Lemma 1 and Appendix F use that condition. An exact
one-dimensional deterministic family satisfies every condition actually listed
in Theorem 5, keeps `|grad f(x_t)|=1` for every iterate, and makes both claimed
right-hand sides converge to zero. An independently implemented checker
recomputes all 12 exact rows and three negative controls.

## Scope & cost

| Item | Reproduction | Claim scope |
| --- | --- | --- |
| Paper | OpenReview `32NvV5zixD`, arXiv v1 | Six official claims in fixed order |
| Methods | Exact rational counterexamples; proof-rate audits; seeded CPU scaling | Literal theorem quantities and schedules |
| New Claim 5 scale | Two sequences, `T=k²`, through `k=64` | Exact asymptotic contradiction for both schedules |
| Hardware | Local CPU | No GPU or Hub Job needed |
| Runtime | Under two minutes for the fixed cumulative command | CPU-only |
| Cost | USD 0 | USD 0 |

Evidence: [Claim 5 exact output](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_5/theorem5_counterexample.json),
[independent check](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_5/theorem5_independent_check.json),
[cumulative verdict](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/final_verdict.json), and
[public GitHub repository](https://github.com/MachineLearning-Nerd/icml26-repro-32NvV5zixD-lion-convergence).

---
<!-- trackio-cell
{"type":"figure","id":"cell_32nv_poster_20260802","created_at":"2026-08-02T22:32:21+00:00","title":"Reproduction poster (poster_embed.html)","pinned":true,"pinned_at":"2026-08-02T22:32:21+00:00","poster":true}
-->
<iframe src="poster_embed.html" title="Lion convergence reproduction poster" style="width:100%;height:680px;border:0"></iframe>
