# Audit report

## Scope

This audit evaluates the six scored convergence claims associated with arXiv `2508.12327v1`. A claim is not marked supported merely because an optimizer decreases a loss on one toy objective. The audit preserves the paper’s stated norm, expectation, assumptions, schedules, dimensions, node counts, and quantifiers.

The campaign has two evidence routes:

1. a source-contract/proof-side route that records theorem anchors, assumptions, rates, and exact substitutions; and
2. an empirical route that regenerates 1,776 seed-level rows over 102 configurations, fits horizon exponents, measures assumptions, and runs independent checkers and negative controls.

Claims 5 and 6 additionally have exact counterexample routes. The authoritative aggregate is [`.openresearch/artifacts/final_verdict.json`](.openresearch/artifacts/final_verdict.json).

## Claim 1 — centralized Lion

- Paper contract: `O(d^(1/2) T^(-1/4))` for the time-average expected `ell_1` gradient norm.
- Source anchor: `thm1++`.
- Production path: `.openresearch/artifacts/claim_1/`, `repro/src/proof_audit.py`, and `repro/src/empirical_scaling.py`.
- Checks: exact rate substitution, measured smoothness/noise/initial conditions, 1,776-row cumulative suite, independent proof and empirical checkers, and negative controls.
- Observed fitted slope: `-0.288` to `-0.283`.
- Verdict: `VERIFIED_SCOPED`.
- Limitation: a finite scaling study and source audit do not replace a universal proof.

## Claim 2 — variance-reduced Lion

- Paper contract: `O(d^(1/2) T^(-1/3))` for the STORM/variance-reduced variant.
- Source anchor: `thm1+++`.
- Production path: `.openresearch/artifacts/claim_2/`, `repro/src/proof_audit.py`, and `repro/src/empirical_scaling.py`.
- Checks: the Claim 1 checks repeated with the paper’s variance-reduced schedule and average-smoothness contract.
- Observed fitted slope: `-0.386` to `-0.379`.
- Verdict: `VERIFIED_SCOPED`.
- Limitation: only the documented synthetic objective family and parameter grid are covered empirically.

## Claim 3 — distributed Lion

- Paper contract: `O(d^(1/2)(nT)^(-1/4))` across `n` distributed nodes.
- Source anchor: `thm3`.
- Production path: `.openresearch/artifacts/claim_3/`, `repro/src/proof_audit.py`, and distributed rows in `repro/src/empirical_scaling.py`.
- Checks: exact substitution plus node scaling for `n=2,4,8`, dimensions, horizons, and deterministic seeds.
- Observed fitted slope: `-0.265` to `-0.254`.
- Verdict: `VERIFIED_SCOPED`.
- Limitation: no claim is made about communication systems or distributed neural-network training.

## Claim 4 — distributed variance reduction

- Paper contract: `O(d^(1/2)(nT)^(-1/3))` for the distributed variance-reduced variant.
- Source anchor: `thm4`.
- Production path: `.openresearch/artifacts/claim_4/`, `repro/src/proof_audit.py`, and `repro/src/empirical_scaling.py`.
- Checks: exact substitution, distributed variance-reduced scaling, measured assumptions, independent checkers, and negative controls.
- Observed fitted slope: `-0.457` to `-0.370`.
- Verdict: `VERIFIED_SCOPED`.
- Limitation: the result is scoped to the audited contract and finite evidence grid.

## Claim 5 — sign-compressed Lion

- Paper contract: the two displayed rates include a `d n^(-1/2)` communication floor.
- Source anchor: `thm5`.
- Production path: `.openresearch/artifacts/claim_5/`, `repro/src/theorem5_counterexample.py`, and `repro/src/check_theorem5_counterexample.py`.
- Exact construction: set `d=1`, `T=k^2`, `n=T^2=k^4`, `beta_1=beta_2=1/2`, `eta=(4k+3)pi/(4k^2)`, `lambda=2/((4k+3)pi)=1/(2 eta T)`, `f_j(x)=1-cos(x)`, and `x_1=-(4k+3)pi/2`.
- Consequence: the listed assumptions pass, the Lion update is a fixed point with `sin(x_t)=1`, and the average `ell_1` gradient remains 1 while both displayed right-hand sides vanish.
- Contract defect: Theorem 5 omits `||x_1||_infinity <= eta`, even though Appendix F uses that condition. The exact family violates the omitted condition.
- Verdict: `FALSIFIED_AS_WRITTEN_MISSING_INITIAL_CONDITION`.
- Limitation: this does not settle the repaired theorem after adding the missing condition.

## Claim 6 — bidirectional variance-reduced compression

- Paper contract: a bidirectional sign-compression rate stated as `O(d^(1/4) T^(-1/4))` in `ell_1`.
- Source anchors: local audit anchors `thm7` and `thm8`; the paper’s relevant theorem/appendix numbering is recorded in [`SOURCE_MANIFEST.md`](SOURCE_MANIFEST.md).
- Production path: `.openresearch/artifacts/claim_6/`, `repro/src/proof_audit.py`, and the committed `raw_counterexample.json`.
- Exact construction: use `f_d(x)=sum_k(1-cos(x_k))`, `n=1`, `sigma=0`, `lambda=0`, `d=T^6`, `x_1=eta 1`, and `eta=d^(-1/2)T^(-1/2)=T^(-7/2)`.
- Consequence: all stated smoothness, lower-bound, bounded-gradient, oracle, and initial-condition assumptions hold, but `A_T >= 0.5 sqrt(d) T^(-3/2)`. Dividing by `d^(1/4)T^(-1/4)` gives a ratio at least `0.5 T^(1/4)`, which diverges.
- Source defect: the displayed claim is `ell_1`, while Appendices G/H derive an `ell_2` estimate; the required norm conversion changes the dimension dependence.
- Verdict: `FALSIFIED_AS_WRITTEN_L1_RATE`.
- Limitation: this does not prove that an appropriately weakened `ell_2` result is false.

## Reproduction and evidence integrity

```bash
uv sync --frozen
uv run --frozen python repro/src/committed_evidence_check.py
uv run --frozen python repro/src/release_validation.py
```

The full historical experiment entrypoint is recorded in every claim artifact:

```bash
uv run --frozen python repro/src/verify_lion.py
```

The root `outputs/` directory is a compatibility surface for the original toy regression. It is not the source of the current six-claim verdict.
