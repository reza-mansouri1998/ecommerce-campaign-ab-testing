"""Check the A/B testing calculations using small, made-up examples."""

import json

import duckdb
import pandas as pd
import pytest

from src.ab_testing import (
    CAMPAIGNS,
    conversion_analysis,
    load_data,
    plan_sample_size,
    recommend_campaign,
    revenue_analysis,
    run_analysis,
    save_results,
    srm_test,
    validate_data,
)


@pytest.fixture
def sample_data():
    allocation = pd.DataFrame({
        "campaign_group": CAMPAIGNS,
        "customers": [4, 4, 4],
    })
    customers = pd.DataFrame({
        "row_id": range(1, 9),
        "variant": ["A"] * 4 + ["B"] * 4,
        "visited": [1, 0, 0, 0, 1, 1, 1, 0],
        "converted": [1, 0, 0, 0, 1, 1, 0, 0],
        "revenue": [20.0, 0, 0, 0, 20.0, 40.0, 0, 0],
    })
    return allocation, customers


# Data quality

def test_valid_customer_data(sample_data):
    validate_data(*sample_data)


@pytest.mark.parametrize(
    "column, value, message",
    [
        ("row_id", 2, "Repeated technical row IDs"),
        ("variant", "C", "Expected both A and B"),
        ("visited", 2, "visited must contain only 0 and 1"),
        ("converted", 2, "converted must contain only 0 and 1"),
        ("revenue", -1.0, "Revenue must be finite"),
        ("revenue", float("inf"), "Revenue must be finite"),
        ("revenue", 0.0, "Conversion and revenue are inconsistent"),
        ("revenue", float("nan"), "missing values"),
    ],
)
def test_invalid_customer_data(sample_data, column, value, message):
    allocation, customers = sample_data
    customers.loc[0, column] = value

    with pytest.raises(ValueError, match=message):
        validate_data(allocation, customers)


def test_allocation_must_match_customer_records(sample_data):
    allocation, customers = sample_data
    allocation.loc[0, "customers"] = 5

    with pytest.raises(ValueError, match="counts do not match"):
        validate_data(allocation, customers)


# Group size and sample size

def test_balanced_groups():
    result = srm_test([100, 100, 100])

    assert result["expected"] == [100, 100, 100]
    assert result["chi_square"] == pytest.approx(0)
    assert result["p_value"] == pytest.approx(1)
    assert result["flag"] is False


def test_unbalanced_groups():
    result = srm_test([80, 20])

    assert result["expected"] == [50, 50]
    assert result["chi_square"] == pytest.approx(36)
    assert result["p_value"] < 0.05
    assert result["flag"] is True


@pytest.mark.parametrize("counts", [[100], [100, 0], [100, 1.5]])
def test_invalid_group_sizes(counts):
    with pytest.raises(ValueError):
        srm_test(counts)


def test_sample_size_matches_experiment_plan():
    result = plan_sample_size()

    assert result["assumed_baseline_pct"] == pytest.approx(1)
    assert result["mde_pp"] == pytest.approx(0.3)
    assert result["target_power"] == pytest.approx(0.8)
    assert result["required_per_group"] == 19_744
    assert result["required_total"] == 39_488


def test_smaller_effect_requires_more_customers():
    assert (
        plan_sample_size(mde=0.001)["required_per_group"]
        > plan_sample_size(mde=0.003)["required_per_group"]
    )


# Conversion

def test_conversion_improvement():
    result = conversion_analysis(100, 1000, 200, 1000)

    assert result["control_rate_pct"] == pytest.approx(10)
    assert result["treatment_rate_pct"] == pytest.approx(20)
    assert result["absolute_lift_pp"] == pytest.approx(10)
    assert result["relative_lift_pct"] == pytest.approx(100)
    assert result["estimated_incremental_conversions"] == pytest.approx(100)
    assert result["test"] == "Two-proportion z-test"
    assert result["p_value"] < 0.05
    assert result["reject_null"] is True

    low, high = result["ci_95_pp"]
    assert 0 < low < 10 < high


def test_equal_conversion_rates():
    result = conversion_analysis(100, 1000, 100, 1000)

    assert result["absolute_lift_pp"] == pytest.approx(0)
    assert result["p_value"] == pytest.approx(1)
    assert result["reject_null"] is False
    assert result["ci_95_pp"][0] < 0 < result["ci_95_pp"][1]


def test_fisher_exact_for_small_counts():
    result = conversion_analysis(1, 10, 4, 10)

    assert result["test"] == "Fisher's exact test"
    assert result["absolute_lift_pp"] == pytest.approx(30)
    assert result["p_value"] == pytest.approx(0.30340557275541796)
    assert result["reject_null"] is False


def test_zero_control_rate():
    result = conversion_analysis(0, 100, 5, 100)

    assert result["absolute_lift_pp"] == pytest.approx(5)
    assert result["relative_lift_pct"] is None


@pytest.mark.parametrize(
    "counts",
    [(1, 0, 1, 10), (11, 10, 1, 10), (-1, 10, 1, 10), (1.5, 10, 1, 10)],
)
def test_invalid_conversion_counts(counts):
    with pytest.raises(ValueError):
        conversion_analysis(*counts)


# Revenue

def test_revenue_includes_customers_who_spent_nothing():
    result = revenue_analysis([0, 10, 0, 10], [0, 20, 20, 0], n_resamples=500)

    assert result["control_per_customer_usd"] == pytest.approx(5)
    assert result["treatment_per_customer_usd"] == pytest.approx(10)
    assert result["difference_per_customer_usd"] == pytest.approx(5)
    assert result["estimated_incremental_revenue_usd"] == pytest.approx(20)

    low, high = result["ci_95_per_customer_usd"]
    assert low <= 5 <= high
    assert result["incremental_revenue_ci_95_usd"] == pytest.approx(
        [low * 4, high * 4]
    )


def test_revenue_bootstrap_is_reproducible():
    a, b = [0, 10, 20], [0, 20, 40]

    first = revenue_analysis(a, b, n_resamples=500, seed=42)
    second = revenue_analysis(a, b, n_resamples=500, seed=42)

    assert first == second


def test_constant_revenue_has_no_sampling_variation():
    result = revenue_analysis([2, 2], [5, 5, 5], n_resamples=100)

    assert result["ci_95_per_customer_usd"] == pytest.approx([3, 3])
    assert result["estimated_incremental_revenue_usd"] == pytest.approx(9)


@pytest.mark.parametrize("values", [[], [-1, 2], [float("nan"), 2]])
def test_invalid_revenue(values):
    with pytest.raises(ValueError):
        revenue_analysis(values, [1, 2], n_resamples=100)


# Business recommendation

@pytest.mark.parametrize(
    "conversion, revenue, srm_flag, expected",
    [
        (
            {"ci_95_pp": [1, 3], "reject_null": True, "absolute_lift_pp": 2},
            {"ci_95_per_customer_usd": [0.2, 0.8], "difference_per_customer_usd": 0.5},
            False, "Consider continuing",
        ),
        (
            {"ci_95_pp": [1, 3], "reject_null": True, "absolute_lift_pp": 2},
            {"ci_95_per_customer_usd": [0.2, 0.8], "difference_per_customer_usd": 0.5},
            True, "investigate allocation",
        ),
        (
            {"ci_95_pp": [-3, -1], "reject_null": True, "absolute_lift_pp": -2},
            {"ci_95_per_customer_usd": [0.2, 0.8], "difference_per_customer_usd": 0.5},
            False, "stopping or redesigning",
        ),
        (
            {"ci_95_pp": [-1, 1], "reject_null": False, "absolute_lift_pp": 0},
            {"ci_95_per_customer_usd": [-0.5, 0.5], "difference_per_customer_usd": 0},
            False, "Collect more evidence",
        ),
        (
            {"ci_95_pp": [0.05, 0.2], "reject_null": True, "absolute_lift_pp": 0.1},
            {"ci_95_per_customer_usd": [0.2, 0.8], "difference_per_customer_usd": 0.5},
            False, "Reconsider the campaign",
        ),
    ],
)
def test_business_recommendation(conversion, revenue, srm_flag, expected):
    assert expected in recommend_campaign(conversion, revenue, srm_flag)


# Integration: read DuckDB, run the analysis and save JSON.

def test_full_analysis_with_temporary_database(tmp_path, sample_data):
    allocation, customers = sample_data
    db_path = tmp_path / "test.duckdb"

    # Recreate only the two tables that the analysis reads.
    staging = allocation.loc[
        allocation.index.repeat(allocation["customers"]), ["campaign_group"]
    ].reset_index(drop=True)

    with duckdb.connect(str(db_path)) as conn:
        conn.execute("CREATE SCHEMA analysis")
        conn.register("sample_staging", staging)
        conn.register("sample_customers", customers)
        conn.execute("""
            CREATE TABLE analysis.stg_hillstrom AS
            SELECT * FROM sample_staging
        """)
        conn.execute("""
            CREATE TABLE analysis.ab_test_customers AS
            SELECT * FROM sample_customers
        """)

    loaded_allocation, loaded_customers = load_data(db_path)
    assert loaded_allocation["customers"].sum() == 12
    assert len(loaded_customers) == 8

    results = run_analysis(db_path)

    assert results["experiment"]["original_customers"] == 12
    assert results["experiment"]["analysis_customers"] == 8
    assert results["data_quality"]["customer_level_checks_passed"] is True
    assert results["srm"]["flag"] is False
    assert results["conversion"]["absolute_lift_pp"] == pytest.approx(25)
    assert results["visits"]["difference_pp"] == pytest.approx(50)
    assert results["revenue"]["difference_per_customer_usd"] == pytest.approx(10)
    assert results["revenue"]["estimated_incremental_revenue_usd"] == pytest.approx(40)
    assert results["planning"]["both_groups_meet_requirement"] is False

    output_path = tmp_path / "output" / "ab_test_results.json"
    save_results(results, output_path)

    assert json.loads(output_path.read_text(encoding="utf-8")) == results
