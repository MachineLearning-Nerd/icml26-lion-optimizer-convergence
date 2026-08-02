# Claim 4 — distributed variance reduction

**Verdict: VERIFIED.** The exact Theorem 4 contract is `O(d^(1/2)(nT)^(-1/3))`.

The same distributed grid with the paper's STORM schedule produced fitted slopes `-0.457…-0.370`, all faster than `-1/3`, and a complete normalized ratio `0.153…0.203`. This directly replaces the old single-point comparison whose VR gap was worse than non-VR.

Evidence: [source contract](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_4/source_audit.md),
[raw distributed-VR rows](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_4/raw_empirical.csv),
[exact rate audit](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_4/raw_proof_audit.json),
[independent check](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_4/independent_empirical_checker_output.json), and
[wrong-schedule control](https://huggingface.co/spaces/DineshAI/32NvV5zixD/blob/main/evidence/claim_4/negative_control_empirical_output.json).
