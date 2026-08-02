"""Independent fail-closed checker for the Theorem 5 counterexample."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / ".openresearch/artifacts/claim_5/theorem5_counterexample.json"
OUTPUT = ROOT / ".openresearch/artifacts/claim_5/theorem5_independent_check.json"


def fraction(value: dict[str, int]) -> Fraction:
    return Fraction(value["numerator"], value["denominator"])


def audit(raw: dict[str, object]) -> dict[str, object]:
    failures = []
    groups: dict[str, list[Fraction]] = {"eta~T^-1/2": [], "eta~n^-1/2": []}
    for row in raw["rows"]:
        k = row["k"]
        T = row["T"]
        n = row["n"]
        eta = fraction(row["eta_over_pi"])
        x1 = fraction(row["x1_over_pi"])
        eta_lambda = fraction(row["eta_lambda"])
        target = fraction(row["claimed_rate_without_constant"])
        ratio = fraction(row["lhs_to_rate_ratio"])
        schedule = row["schedule"]

        expected_n = T * T if schedule == "eta~T^-1/2" else T
        expected_target = Fraction(1, k) + Fraction(1, k * k) if schedule == "eta~T^-1/2" else Fraction(2, k)
        checks = (
            T == k * k,
            n == expected_n,
            eta == Fraction(4 * k + 3, 4 * k * k),
            x1 == Fraction(-(4 * k + 3), 2),
            eta_lambda == Fraction(1, 2 * T),
            (1 - eta_lambda) * x1 - eta == x1,
            target == expected_target,
            ratio == 1 / target,
            fraction(row["gradient_l1"]) == 1,
            fraction(row["objective_gap"]) == 1,
        )
        if not all(checks):
            failures.append(f"row {schedule}, k={k}")
        groups[schedule].append(ratio)

    for schedule, ratios in groups.items():
        if not ratios or not all(b > a for a, b in zip(ratios, ratios[1:])):
            failures.append(f"non-diverging ratio: {schedule}")

    assumption_keys = {
        "per_worker_L_smooth",
        "unbiased_stochastic_gradient",
        "noise_variance_at_most_sigma_squared",
        "objective_lower_bounded",
        "initial_gap_at_most_delta_f",
        "stochastic_gradient_infinity_norm_at_most_G",
        "independent_worker_compressors",
        "beta2_squared_le_beta1_le_sqrt_beta2",
        "lambda_at_allowed_upper_bound",
    }
    if set(raw["assumption_audit"]) != assumption_keys or not all(raw["assumption_audit"].values()):
        failures.append("assumption audit")
    if raw["paper"]["source_sha256"] != "cca5c0649acd36faff8eb63857d25811b009c6ad9ffa4b8810ae65e27b625688":
        failures.append("paper source hash")

    return {
        "schema": "theorem5-independent-check-v1",
        "passed": not failures,
        "failures": failures,
        "rows_recomputed": len(raw["rows"]),
        "implementation": "Independent standard-library parser; imports no counterexample implementation.",
        "checks": [
            "exact fixed-point identity",
            "both exact schedule substitutions",
            "both vanishing claimed rates",
            "strictly diverging lhs/rate ratios",
            "complete listed-assumption contract",
            "pinned paper-source hash",
        ],
    }


def main() -> None:
    raw = json.loads(RAW.read_text(encoding="utf-8"))
    result = audit(raw)
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{'PASS' if result['passed'] else 'FAIL'}: wrote {OUTPUT.relative_to(ROOT)}")
    if not result["passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
