# Conclusion

---
<!-- trackio-cell
{"type":"markdown","id":"cell_32nv_conclusion_20260802","created_at":"2026-08-02T22:32:22+00:00","title":"Publication conclusion","pinned":true,"pinned_at":"2026-08-02T22:32:22+00:00"}
-->
Claims 1–4 are supported by the retained exact rate substitutions, multi-axis
seeded experiments, assumption measurements, independent parsers, and
corrupt-evidence controls. Claim 6 remains falsified by its already judged
periodic-family counterexample.

Claim 5 is now conclusively falsified as written: its missing initial-point
condition admits a fixed point with exact gradient norm 1 while either claimed
rate vanishes. This is a statement-level result under every condition the
theorem actually lists. It does not claim that the theorem remains false after
adding `||x1||∞ ≤ eta`.

## Reproduction

```bash
uv run --frozen python repro/src/verify_lion.py
```

The Claim 5 constructor and independent audit are deterministic and reproduce
byte-for-byte. All work used local CPU at USD 0; no GPU or Hugging Face Job was
used. The historical toy pages remain nested under Executive summary for
provenance and are not presented as the current claim evidence.
