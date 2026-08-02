# Claim 2 — STORM Lion

**Verdict: VERIFIED.** The exact Theorem 2 contract is `O(d^(1/2)T^(-1/3))` under average smoothness.

Across `d=16,64,256` and `T=256…4096`, fitted slopes were `-0.386…-0.379`; every upper confidence endpoint remained faster than `-1/3`. The complete normalized ratio stayed in `0.162…0.191`, and the maximum measured average-smoothness ratio was below the certified `L=1`.

Evidence: [source contract](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_2/source_audit.md),
[raw empirical rows](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_2/raw_empirical.csv),
[exact rate audit](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_2/raw_proof_audit.json),
[independent check](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_2/independent_empirical_checker_output.json), and
[average-smoothness control](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_2/negative_control_empirical_output.json).
