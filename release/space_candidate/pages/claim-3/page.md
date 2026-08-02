# Claim 3 — distributed Lion

**Verdict: VERIFIED.** The exact Theorem 3 contract is `O(d^(1/2)(nT)^(-1/4))`.

The experiment crossed `d=32,128`, `n=2,4,8`, `T=256…2048`, and 16 deterministic seed lanes. Fitted slopes were `-0.265…-0.254`; the normalized ratio stayed in `0.253…0.265`. Worker phases create measured heterogeneity while their average objective remains lower bounded and smooth.

Evidence: [source contract](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_3/source_audit.md),
[raw distributed rows](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_3/raw_empirical.csv),
[exact rate audit](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_3/raw_proof_audit.json),
[independent check](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_3/independent_empirical_checker_output.json), and
[heterogeneity control](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_3/negative_control_empirical_output.json).
