# Output provenance

The files in this directory are retained for compatibility with the original `verify_lion.py` entrypoint.

`verdict.json` and `verify_run.log` contain the historical `d=10` toy regression output. Their `6/6` line is not the authoritative result for this repository and must not be used as the current paper-claim verdict.

Use these files for the old baseline only. The authoritative result is:

- [`.openresearch/artifacts/final_verdict.json`](../.openresearch/artifacts/final_verdict.json)
- [`.openresearch/artifacts/claim_1/`](../.openresearch/artifacts/claim_1/) through [`claim_6/`](../.openresearch/artifacts/claim_6/)
- [`repro/src/committed_evidence_check.py`](../repro/src/committed_evidence_check.py)

The authoritative vector is four verified scoped claims followed by two falsified-as-written claims.
