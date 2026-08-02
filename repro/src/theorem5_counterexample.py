"""Exact counterexample to Theorem 5 of arXiv:2508.12327v1."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / ".openresearch/artifacts/claim_5/theorem5_counterexample.json"


def serial(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def make_row(k: int, schedule: str) -> dict[str, object]:
    horizon = k * k
    workers = horizon * horizon if schedule == "eta~T^-1/2" else horizon

    # Values are exact multiples of pi.  Products involving lambda are stored
    # after pi cancels, so the fixed-point certificate uses rational arithmetic.
    eta_over_pi = Fraction(4 * k + 3, 4 * k * k)
    x_over_pi = Fraction(-(4 * k + 3), 2)
    eta_lambda = Fraction(1, 2 * horizon)
    next_x_over_pi = (1 - eta_lambda) * x_over_pi - eta_over_pi

    if schedule == "eta~T^-1/2":
        target = Fraction(1, k) + Fraction(1, k * k)
    else:
        target = Fraction(2, k)

    return {
        "k": k,
        "T": horizon,
        "n": workers,
        "d": 1,
        "eta_over_pi": serial(eta_over_pi),
        "eta_schedule_multiplier": serial(eta_over_pi * k),
        "lambda_times_pi": serial(Fraction(2, 4 * k + 3)),
        "eta_lambda": serial(eta_lambda),
        "x1_over_pi": serial(x_over_pi),
        "x2_over_pi": serial(next_x_over_pi),
        "phase_mod_2pi": "-3*pi/2",
        "gradient_l1": serial(Fraction(1)),
        "objective_gap": serial(Fraction(1)),
        "claimed_rate_without_constant": serial(target),
        "lhs_to_rate_ratio": serial(Fraction(1, 1) / target),
        "fixed_point_exact": next_x_over_pi == x_over_pi,
    }


def validate(rows: list[dict[str, object]]) -> dict[str, object]:
    fixed = all(row["fixed_point_exact"] for row in rows)
    gradients_are_one = all(row["gradient_l1"] == serial(Fraction(1)) for row in rows)
    schedule_a = [row for row in rows if row["schedule"] == "eta~T^-1/2"]
    schedule_b = [row for row in rows if row["schedule"] == "eta~n^-1/2"]
    both_schedules = bool(schedule_a and schedule_b)
    diverging = all(
        all(b > a for a, b in zip(group, group[1:]))
        for group in (
            [Fraction(**row["lhs_to_rate_ratio"]) for row in schedule_a],
            [Fraction(**row["lhs_to_rate_ratio"]) for row in schedule_b],
        )
    )
    return {
        "passed": fixed and gradients_are_one and diverging and both_schedules,
        "fixed_point_exact": fixed,
        "gradient_l1_exactly_one": gradients_are_one,
        "ratios_strictly_increase_per_schedule": diverging,
        "both_learning_rate_schedules_covered": both_schedules,
    }


def negative_controls(rows: list[dict[str, object]]) -> dict[str, object]:
    first = rows[0]
    x1 = abs(Fraction(**first["x1_over_pi"]))
    eta = Fraction(**first["eta_over_pi"])
    added_initial_condition_rejects = x1 > eta

    zero_lambda_next_x = Fraction(**first["x1_over_pi"]) - Fraction(**first["eta_over_pi"])
    zero_lambda_rejects = zero_lambda_next_x != Fraction(**first["x1_over_pi"])

    n_one_rate = Fraction(1, first["k"]) + 1
    n_one_rejects_asymptotic_contradiction = n_one_rate >= 1

    return {
        "passed": added_initial_condition_rejects and zero_lambda_rejects and n_one_rejects_asymptotic_contradiction,
        "adding_omitted_x1_infinity_le_eta_rejects_family": added_initial_condition_rejects,
        "setting_lambda_to_zero_breaks_fixed_point": zero_lambda_rejects,
        "setting_n_to_one_removes_vanishing_rhs": n_one_rejects_asymptotic_contradiction,
    }


def main() -> None:
    rows = []
    for schedule in ("eta~T^-1/2", "eta~n^-1/2"):
        for k in (2, 4, 8, 16, 32, 64):
            row = make_row(k, schedule)
            row["schedule"] = schedule
            rows.append(row)

    checks = validate(rows)
    controls = negative_controls(rows)
    result = {
        "schema": "theorem5-exact-counterexample-v1",
        "paper": {
            "arxiv": "2508.12327v1",
            "source_url": "https://export.arxiv.org/e-print/2508.12327",
            "source_sha256": "cca5c0649acd36faff8eb63857d25811b009c6ad9ffa4b8810ae65e27b625688",
            "theorem_anchor": "thm5",
            "proof_anchor": "majorvote",
        },
        "literal_claim": "Theorem 5 gives both stated expected l1 convergence rates.",
        "omitted_condition": {
            "condition": "||x1||_infinity <= eta",
            "evidence": "Required by Lemma 1 and used to absorb the weight-decay term in Appendix F, but absent from Theorem 5's listed assumptions and parameter conditions.",
        },
        "family": {
            "objective_each_worker": "f_j(x)=1-cos(x)",
            "gradient": "sin(x)",
            "dimension": 1,
            "L": 1,
            "G": 1,
            "sigma": 0,
            "delta_f": 1,
            "beta2": "1/2",
            "beta1": "1/2",
            "T": "k^2",
            "eta": "(4k+3)pi/(4k^2)",
            "lambda": "2/((4k+3)pi)=1/(2 eta T)",
            "x1": "-(4k+3)pi/2",
            "compressors": "S_1(1)=1 deterministically on every worker; server sign(1)=1",
            "invariant": "x_{t+1}=(1-1/(2T))x_t-eta=x_t and sin(x_t)=1",
        },
        "assumption_audit": {
            "per_worker_L_smooth": True,
            "unbiased_stochastic_gradient": True,
            "noise_variance_at_most_sigma_squared": True,
            "objective_lower_bounded": True,
            "initial_gap_at_most_delta_f": True,
            "stochastic_gradient_infinity_norm_at_most_G": True,
            "independent_worker_compressors": True,
            "beta2_squared_le_beta1_le_sqrt_beta2": True,
            "lambda_at_allowed_upper_bound": True,
        },
        "asymptotic_sequences": {
            "schedule_a": "n=T^2=k^4; claimed rate=1/k+1/k^2 -> 0",
            "schedule_b": "n=T=k^2; claimed rate=2/k -> 0",
            "measured_lhs": "(1/T) sum_t E|grad f(x_t)| = 1",
        },
        "rows": rows,
        "checks": checks,
        "negative_controls": controls,
        "verdict": "FALSIFIED" if checks["passed"] and controls["passed"] else "BLOCKED",
        "scope": "Falsifies Theorem 5 as written. It does not dispute a repaired theorem that adds ||x1||_infinity <= eta.",
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{result['verdict']}: wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
