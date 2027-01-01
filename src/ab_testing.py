"""Analyze the predefined Hillstrom A/B experiment and save the results."""

import json
from math import ceil
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import (
    confint_proportions_2indep,
    proportion_effectsize,
    proportions_ztest,
)


ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "processed" / "analytics.duckdb"
RESULTS_PATH = ROOT / "data" / "processed" / "ab_test_results.json"

# Fixed choices from reports/experiment_plan.md.
ALPHA = 0.05
TARGET_POWER = 0.80
BASELINE = 0.01
MDE = 0.003
BOOTSTRAP_RESAMPLES = 10_000
SEED = 42

CAMPAIGNS = ["No E-Mail", "Mens E-Mail", "Womens E-Mail"]


def load_data(db_path=DB_PATH):
    """Read allocation counts and customer outcomes without modifying DuckDB."""
    with duckdb.connect(str(db_path), read_only=True) as conn:
        allocation = conn.execute("""
            select campaign_group, count(*) as customers
            from analysis.stg_hillstrom
            group by campaign_group
        """).fetchdf()

        customers = conn.execute("""
            select row_id, variant, visited, converted, revenue
            from analysis.ab_test_customers
            order by row_id
        """).fetchdf()

    return allocation, customers


def validate_data(allocation, customers):
    """Check that the planned comparison contains valid customer records."""
    required = {"row_id", "variant", "visited", "converted", "revenue"}
    if not required.issubset(customers.columns):
        raise ValueError("Missing required customer columns.")
    if customers.empty or customers[list(required)].isna().any().any():
        raise ValueError("Customer records are empty or contain missing values.")
    if not customers["row_id"].is_unique:
        raise ValueError("Repeated technical row IDs.")
    if set(customers["variant"]) != {"A", "B"}:
        raise ValueError("Expected both A and B, with no other variants.")

    for column in ["visited", "converted"]:
        if not customers[column].isin([0, 1]).all():
            raise ValueError(f"{column} must contain only 0 and 1.")

    revenue = customers["revenue"].to_numpy(dtype=float)
    if not np.isfinite(revenue).all() or (revenue < 0).any():
        raise ValueError("Revenue must be finite and non-negative.")
    if not customers["converted"].eq(customers["revenue"].gt(0)).all():
        raise ValueError("Conversion and revenue are inconsistent.")

    if set(allocation["campaign_group"]) != set(CAMPAIGNS):
        raise ValueError("Expected the three original campaign groups.")
    if not allocation["campaign_group"].is_unique:
        raise ValueError("Repeated campaign group in allocation summary.")

    counts = allocation.set_index("campaign_group")["customers"]
    if not np.isfinite(counts.to_numpy(dtype=float)).all() or (counts <= 0).any():
        raise ValueError("Campaign group sizes must be positive.")
    if (counts % 1 != 0).any():
        raise ValueError("Campaign group sizes must be integers.")

    ab_counts = customers.groupby("variant").size()
    if counts["No E-Mail"] != ab_counts["A"] or counts["Mens E-Mail"] != ab_counts["B"]:
        raise ValueError("Selected customer counts do not match the original groups.")


def srm_test(observed, alpha=ALPHA):
    """Compare observed group sizes with equal expected allocation."""
    observed = np.asarray(observed, dtype=float)
    if len(observed) < 2 or not np.isfinite(observed).all() or (observed <= 0).any():
        raise ValueError("Provide at least two positive finite group counts.")
    if (observed % 1 != 0).any():
        raise ValueError("Group counts must be integers.")

    expected = np.full(len(observed), observed.sum() / len(observed))
    statistic, p_value = stats.chisquare(observed, f_exp=expected)

    return {
        "observed": observed.astype(int).tolist(),
        "expected": expected.tolist(),
        "chi_square": float(statistic),
        "p_value": float(p_value),
        "flag": bool(p_value < alpha),
    }


def plan_sample_size(baseline=BASELINE, mde=MDE, alpha=ALPHA, power=TARGET_POWER):
    """Calculate the approximate equal-arm sample size for a future test."""
    if not 0 < baseline < 1 or not 0 < mde < 1 - baseline:
        raise ValueError("Baseline and MDE must define valid conversion rates.")
    if not 0 < alpha < 1 or not 0 < power < 1:
        raise ValueError("Alpha and power must be between zero and one.")

    effect_size = abs(proportion_effectsize(baseline + mde, baseline))
    per_group = ceil(NormalIndPower().solve_power(
        effect_size=effect_size,
        alpha=alpha,
        power=power,
        ratio=1,
        alternative="two-sided",
    ))

    return {
        "assumed_baseline_pct": baseline * 100,
        "assumed_treatment_pct": (baseline + mde) * 100,
        "mde_pp": mde * 100,
        "target_power": power,
        "alpha": alpha,
        "required_per_group": per_group,
        "required_total": per_group * 2,
    }


def conversion_analysis(k_a, n_a, k_b, n_b):
    """Compare conversion rates. B minus A is the estimated treatment effect."""
    for conversions, customers in [(k_a, n_a), (k_b, n_b)]:
        if not isinstance(customers, (int, np.integer)) or not isinstance(conversions, (int, np.integer)):
            raise ValueError("Customer and conversion counts must be integers.")
        if customers <= 0 or conversions < 0 or conversions > customers:
            raise ValueError("Invalid conversion count or customer denominator.")

    p_a, p_b = k_a / n_a, k_b / n_b
    lift = p_b - p_a
    relative_lift = lift / p_a * 100 if p_a > 0 else None

    pooled_rate = (k_a + k_b) / (n_a + n_b)
    expected_cells = [
        n_a * pooled_rate, n_a * (1 - pooled_rate),
        n_b * pooled_rate, n_b * (1 - pooled_rate),
    ]
    if min(expected_cells) >= 5:
        _, p_value = proportions_ztest(
            count=[k_b, k_a], nobs=[n_b, n_a], alternative="two-sided"
        )
        test = "Two-proportion z-test"
    else:
        _, p_value = stats.fisher_exact(
            [[k_b, n_b - k_b], [k_a, n_a - k_a]], alternative="two-sided"
        )
        test = "Fisher's exact test"

    low, high = confint_proportions_2indep(
        count1=k_b, nobs1=n_b,
        count2=k_a, nobs2=n_a,
        method="newcomb", compare="diff", alpha=ALPHA,
    )

    return {
        "control_rate_pct": p_a * 100,
        "treatment_rate_pct": p_b * 100,
        "absolute_lift_pp": lift * 100,
        "relative_lift_pct": relative_lift,
        "estimated_incremental_conversions": lift * n_b,
        "test": test,
        "smallest_expected_count": min(expected_cells),
        "p_value": float(p_value),
        "ci_95_pp": [float(low * 100), float(high * 100)],
        "reject_null": bool(p_value < ALPHA),
    }


def revenue_analysis(revenue_a, revenue_b, n_resamples=BOOTSTRAP_RESAMPLES, seed=SEED):
    """Bootstrap the difference in mean revenue with zero spend included."""
    revenue_a = np.asarray(revenue_a, dtype=float)
    revenue_b = np.asarray(revenue_b, dtype=float)

    for values in [revenue_a, revenue_b]:
        if values.ndim != 1 or len(values) == 0:
            raise ValueError("Provide non-empty one-dimensional revenue arrays.")
        if not np.isfinite(values).all() or (values < 0).any():
            raise ValueError("Revenue must be finite and non-negative.")
    if n_resamples <= 0:
        raise ValueError("The number of bootstrap resamples must be positive.")

    n_a, n_b = len(revenue_a), len(revenue_b)
    mean_a, mean_b = revenue_a.mean(), revenue_b.mean()
    lift = mean_b - mean_a

    rng = np.random.default_rng(seed)
    differences = np.empty(n_resamples)
    batch_size = 100

    # Same resampling procedure and seed as the verified notebook.
    for start in range(0, n_resamples, batch_size):
        stop = min(start + batch_size, n_resamples)
        size = stop - start

        sampled_a = rng.choice(revenue_a, size=(size, n_a), replace=True).mean(axis=1)
        sampled_b = rng.choice(revenue_b, size=(size, n_b), replace=True).mean(axis=1)
        differences[start:stop] = sampled_b - sampled_a

    low, high = np.quantile(differences, [ALPHA / 2, 1 - ALPHA / 2])

    return {
        "control_per_customer_usd": float(mean_a),
        "treatment_per_customer_usd": float(mean_b),
        "difference_per_customer_usd": float(lift),
        "ci_95_per_customer_usd": [float(low), float(high)],
        "estimated_incremental_revenue_usd": float(lift * n_b),
        "incremental_revenue_ci_95_usd": [float(low * n_b), float(high * n_b)],
        "bootstrap_resamples": n_resamples,
        "seed": seed,
    }


def recommend_campaign(conversion, revenue, srm_flag, mde_pp=MDE * 100):
    """Apply the predefined business decision criteria."""
    conversion_low, conversion_high = conversion["ci_95_pp"]
    revenue_high = revenue["ci_95_per_customer_usd"][1]

    if srm_flag:
        return "Collect more evidence before making a decision; investigate allocation."
    if conversion_high < 0 or revenue_high < 0:
        return "Consider stopping or redesigning the campaign; the evidence suggests harm."
    if conversion_high < mde_pp:
        return "Reconsider the campaign if the hypothetical MDE reflects the business requirement."
    if (
        conversion["reject_null"]
        and conversion_low > 0
        and conversion["absolute_lift_pp"] >= mde_pp
        and revenue["difference_per_customer_usd"] >= 0
    ):
        return "Consider continuing the campaign, subject to commercial checks. Confirm costs and margins before scaling."
    return "Collect more evidence before deciding whether to continue the campaign."


def run_analysis(db_path=DB_PATH):
    """Run the full planned analysis and return dashboard-ready results."""
    allocation, customers = load_data(db_path)
    validate_data(allocation, customers)

    group_a = customers.loc[customers["variant"] == "A"]
    group_b = customers.loc[customers["variant"] == "B"]
    n_a, n_b = len(group_a), len(group_b)
    k_a, k_b = int(group_a["converted"].sum()), int(group_b["converted"].sum())

    original_counts = allocation.set_index("campaign_group")["customers"].reindex(CAMPAIGNS)
    srm_all = srm_test(original_counts.to_numpy())
    srm_ab = srm_test([n_a, n_b])
    srm_flag = srm_all["flag"] or srm_ab["flag"]

    planning = plan_sample_size()
    planning["available_control"] = n_a
    planning["available_treatment"] = n_b
    planning["both_groups_meet_requirement"] = min(n_a, n_b) >= planning["required_per_group"]

    conversion = conversion_analysis(k_a, n_a, k_b, n_b)
    revenue = revenue_analysis(group_a["revenue"], group_b["revenue"])

    visits_a = float(group_a["visited"].mean() * 100)
    visits_b = float(group_b["visited"].mean() * 100)

    return {
        "experiment": {
            "duration_weeks": 2,
            "original_customers": int(original_counts.sum()),
            "analysis_customers": n_a + n_b,
            "control_customers": n_a,
            "treatment_customers": n_b,
            "control_conversions": k_a,
            "treatment_conversions": k_b,
        },
        "data_quality": {"customer_level_checks_passed": True},
        "srm": {
            "original_group_order": CAMPAIGNS,
            "all_groups": srm_all,
            "selected_pair": srm_ab,
            "flag": srm_flag,
        },
        "planning": planning,
        "conversion": conversion,
        "visits": {
            "control_rate_pct": visits_a,
            "treatment_rate_pct": visits_b,
            "difference_pp": visits_b - visits_a,
        },
        "revenue": revenue,
        "recommendation": recommend_campaign(conversion, revenue, srm_flag),
        "limitations": [
            "Existing randomized experiment with a two-week observation period.",
            "Revenue and visits are exploratory secondary outcomes.",
            "Campaign costs and product margins are unavailable; profit and ROI cannot be calculated.",
            "Results may not generalize to other populations or time periods.",
        ],
    }


def save_results(results, path=RESULTS_PATH):
    """Save analysis output for the dashboard."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(results, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )


def main():
    results = run_analysis()
    save_results(results)

    conversion = results["conversion"]
    revenue = results["revenue"]

    print(f"Customers analyzed: {results['experiment']['analysis_customers']:,}")
    print(f"SRM flag: {results['srm']['flag']}")
    print(f"Required sample per group: {results['planning']['required_per_group']:,}")
    print(f"Conversion lift: {conversion['absolute_lift_pp']:+.3f} pp")
    print(f"P-value: {conversion['p_value']:.6g}")
    print(f"Revenue lift per customer: USD {revenue['difference_per_customer_usd']:+.3f}")
    print(f"Estimated incremental revenue: USD {revenue['estimated_incremental_revenue_usd']:,.2f}")
    print(f"Recommendation: {results['recommendation']}")
    print(f"Results saved to: {RESULTS_PATH}")


if __name__ == "__main__":
    main()
