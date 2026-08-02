# Claim 5 final evaluation

Verdict: **FALSIFIED**

Theorem 5 omits ||x1||_infinity <= eta although Appendix F uses it. An exact deterministic periodic family satisfies every listed assumption and keeps the l1 gradient at 1 while both claimed right-hand sides vanish.

Git SHA: `91a1fd0867cae02689fe64fda3d8764129756705`
Fixed command: `uv run --frozen python repro/src/verify_lion.py`
Cumulative CPU runtime before packaging: `0.001216` seconds
