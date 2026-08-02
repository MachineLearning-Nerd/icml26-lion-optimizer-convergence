# Claim 5 — unbiased sign compression

**Verdict: FALSIFIED as Theorem 5 is written.**

The theorem claims the two complete rates
`O(sqrt(d/T)+d/sqrt(n))` and `O(sqrt(n)/T+d/sqrt(n))`. It lists
Assumptions 1+, 3+, 0+, bounded gradients, `beta2=1/2`, the momentum range,
the compressors, and `lambda ≤ 1/(2 eta T)`. It does **not** list the initial
condition `||x1||∞ ≤ eta`. Lemma 1 requires that condition, and Appendix F uses
it when replacing the weight-decay inner product by half the gradient norm.

## Exact counterexample

For every integer `k≥1`, set

- every worker's objective to `f_j(x)=1−cos(x)` in `d=1`;
- `T=k²`, `eta=(4k+3)pi/(4k²)`, `lambda=2/((4k+3)pi)`;
- `x1=−(4k+3)pi/2`, `beta1=beta2=1/2`;
- deterministic exact gradients, so `L=G=1`, `sigma=0`, and `Delta_f=1`.

At this phase, `sin(x1)=1`. Every worker's unbiased sign is deterministically
`+1`, as is the server sign. Since `eta*lambda=1/(2T)`, exact arithmetic gives

`x_(t+1) = (1−1/(2T))x_t−eta = x_t`.

Therefore `(1/T) sum E|grad f(x_t)|=1`. For the first learning-rate choice take
`n=T²=k⁴`; its claimed rate is `1/k+1/k² → 0`. For the second take `n=T=k²`;
its claimed rate is `2/k → 0`. The observed exact LHS/rate ratios reach
`4096/65` and `32` at `k=64` and diverge.

## Independent and negative checks

A separate standard-library parser imports none of the constructor and
recomputes every fixed-point identity, schedule, rate, and ratio. It passes all
12 rows. Three mutations are rejected: adding the omitted initial condition,
setting `lambda=0`, and setting `n=1`.

Scope: this falsifies Theorem 5 as stated, not a repaired theorem that adds
`||x1||∞ ≤ eta`. The older finite scaling experiment remains available as
support for that repaired interpretation but cannot verify the literal theorem.

Evidence: [exact counterexample](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_5/theorem5_counterexample.json),
[independent audit](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_5/theorem5_independent_check.json),
[constructor](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/repro/src/theorem5_counterexample.py),
[independent checker](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/repro/src/check_theorem5_counterexample.py),
[rerun command](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_5/counterexample_command.txt),
[integrity manifest](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_5/counterexample_manifest.sha256),
[source audit](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_5/source_audit.md), and
[final evaluation](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_5/EVAL.md).
