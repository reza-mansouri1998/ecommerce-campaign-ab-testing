"""Historical email campaign results, read from the saved A/B analysis."""

import json
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


ROOT = Path(__file__).resolve().parents[1]
RESULTS_PATH = ROOT / "data" / "processed" / "ab_test_results.json"

if not RESULTS_PATH.is_file():
    RESULTS_PATH = ROOT / "app" / "ab_test_results.json"

# Use the same colours for each group throughout the dashboard.
CONTROL = "#A5B5D2"
TREATMENT = "#496995"
INK = "#1E3156"
GRID = "#E0E5EC"
GROUP_NAMES = ["No email (A)", "Menswear email (B)"]
MUTED = "#748195"
CHART_CONFIG = {"displaylogo": False, "responsive": True}


def load_results(path=RESULTS_PATH):
    """Read the results saved by src/ab_testing.py."""
    with Path(path).open(encoding="utf-8") as file:
        results = json.load(file)

    required_fields = {
        "experiment": (
            "duration_weeks", "original_customers", "analysis_customers",
            "control_customers", "treatment_customers", "control_conversions",
            "treatment_conversions",
        ),
        "data_quality": ("customer_level_checks_passed",),
        "srm": ("original_group_order", "all_groups", "selected_pair", "flag"),
        "planning": (
            "assumed_baseline_pct", "assumed_treatment_pct", "mde_pp",
            "target_power", "alpha", "required_per_group", "required_total",
            "both_groups_meet_requirement",
        ),
        "conversion": (
            "control_rate_pct", "treatment_rate_pct", "absolute_lift_pp",
            "relative_lift_pct", "estimated_incremental_conversions",
            "ci_95_pp", "p_value", "reject_null", "test",
        ),
        "visits": ("control_rate_pct", "treatment_rate_pct", "difference_pp"),
        "revenue": (
            "control_per_customer_usd", "treatment_per_customer_usd",
            "difference_per_customer_usd", "ci_95_per_customer_usd",
            "estimated_incremental_revenue_usd", "incremental_revenue_ci_95_usd",
            "bootstrap_resamples",
        ),
    }
    if not isinstance(results, dict):
        raise ValueError("The results file should contain a JSON object.")
    for section, fields in required_fields.items():
        if section not in results or not isinstance(results[section], dict):
            raise ValueError(f"Missing section: {section}")
        if any(field not in results[section] for field in fields):
            raise ValueError(f"Missing fields in: {section}")

    for key in ("all_groups", "selected_pair"):
        group_check = results["srm"][key]
        if not isinstance(group_check, dict) or not {"observed", "p_value"}.issubset(group_check):
            raise ValueError(f"Missing group check: {key}")
    if not isinstance(results.get("recommendation"), str):
        raise ValueError("Missing recommendation.")
    return results


def money(value, decimals=2):
    """Format dollars, including amounts below zero."""
    sign = "-" if value < 0 else ""
    return f"{sign}${abs(value):,.{decimals}f}"


def signed_money(value, decimals=2):
    return f"{'+' if value >= 0 else '-'}${abs(value):,.{decimals}f}"


# The same blue palette and page structure are used in the energy dashboard.
# The data and decisions remain entirely from ab_test_results.json.
STYLE = """
<style>
    .stApp { background: #FAFBFD; color: #1E3156; }
    [data-testid="stHeader"] { background: #FAFBFD; }
    [data-testid="stSidebar"] { background: #E8EFF8; color: #1E3156; }
    .block-container {
        max-width: 1320px;
        padding: 3.75rem 4.75rem 3rem;
    }
    .hero {
        background: linear-gradient(112deg, #1E3156, #496995);
        border-radius: 16px;
        color: #FFFFFF;
        padding: 28px 30px;
        margin: 0 0 22px;
    }
    .hero.compact { padding: 16px 24px; }
    .hero .eyebrow {
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.14em;
        color: #FDD6CD;
        margin: 0 0 10px;
    }
    .hero h1 {
        color: #FFFFFF !important;
        font-size: 38px;
        line-height: 1.22;
        font-weight: 700;
        letter-spacing: -0.02em;
        margin: 0;
        padding: 13px 0 18px;
    }
    .hero.compact h1 { font-size: 29px; padding: 10px 0 12px; }
    .hero p {
        color: #E8EFF8;
        margin: 0;
        font-size: 16px;
        line-height: 1.6;
    }
    [data-testid="stMetric"] {
        border: 1px solid rgba(165, 181, 210, 0.55);
        border-radius: 12px;
        background: transparent;
        padding: 16px 18px;
    }
    [data-testid="stMetricValue"] { font-size: 27px; font-weight: 400; }
    [data-testid="stMetricLabel"] p {
        font-size: 14px;
        white-space: normal;
        line-height: 1.3;
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        line-height: 1.55;
    }
    @media (max-width: 1100px) {
        .block-container { padding: 3.4rem 2rem 2.5rem; }
        .hero h1 { font-size: 32px; }
    }
    @media (max-width: 640px) {
        .block-container { padding: 3.2rem 1rem 2rem; }
        .hero, .hero.compact { padding: 18px; }
        .hero h1, .hero.compact h1 { font-size: 27px; }
        [data-testid="stMetric"] { padding: 13px 16px; }
    }
</style>
"""


def hero(compact=False):
    """Match the gradient heading used in the energy-management project."""
    description = (
        "<p>Explore whether the menswear email led to more purchases and revenue, "
        "and what the results mean for the business.</p>"
        if not compact else ""
    )
    css_class = "hero compact" if compact else "hero"
    st.markdown(
        f'<div class="{css_class}">'
        '<div class="eyebrow">HILLSTROM EMAIL CAMPAIGN · HISTORICAL EXPERIMENT</div>'
        "<h1>E-commerce Campaign A/B Testing</h1>"
        f"{description}</div>",
        unsafe_allow_html=True,
    )


def sidebar(results):
    exp = results["experiment"]
    with st.sidebar:
        st.markdown("### E-commerce A/B Test")
        st.caption("Marketing campaign effectiveness · Historical study")
        page = st.radio(
            "Explore the results",
            ["Overview", "Conversion", "Revenue", "Evaluation"],
            label_visibility="collapsed",
            key="page",
        )
        st.divider()
        st.markdown(f"**Experiment duration:** {exp['duration_weeks']} weeks")
        st.caption(f"Original dataset: {exp['original_customers']:,} customers")
        st.caption(f"A/B comparison: {exp['analysis_customers']:,} customers")
        st.caption("Read-only · saved experiment results")
    return page


def metrics(items):
    """A row of small bordered cards, consistent across pages."""
    for column, (label, value) in zip(st.columns(len(items)), items):
        with column:
            st.metric(label, value, border=True)


def chart_style(fig, height=260):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Source Sans, Arial, sans-serif",
            color=MUTED,
            size=12,
        ),
        showlegend=False,
        height=height,
        margin=dict(l=115, r=42, t=16, b=55),
        hoverlabel=dict(bgcolor="white", font_color=INK),
    )
    return fig


def comparison_chart(values, labels, axis_title, prefix="", suffix="", height=260):
    """Compare the two groups with the same blue bar style as the reference."""
    fig = go.Figure(go.Bar(
        x=values, y=GROUP_NAMES, orientation="h",
        marker=dict(color=[CONTROL, TREATMENT], line=dict(color="#8396B3", width=0.6)),
        width=0.61,
        text=labels,
        textposition="outside", textfont=dict(size=13, color=MUTED),
        cliponaxis=False,
        hovertemplate="%{y}<br>%{text}<extra></extra>",
    ))
    chart_style(fig, height)
    max_value = max(max(values), 0.01)
    min_value = min(min(values), 0)
    span = max_value - min_value
    fig.update_layout(
        xaxis=dict(
            title=axis_title,
            range=[min_value - (span * 0.15 if min_value < 0 else 0), max_value + span * 0.35],
            tickprefix=prefix, ticksuffix=suffix, gridcolor=GRID,
            zerolinecolor="#A5B5D2", fixedrange=True, nticks=5,
            tickfont=dict(size=12, color=MUTED),
        ),
        yaxis=dict(
            autorange="reversed", showgrid=False, ticks="", fixedrange=True,
            automargin=True, tickfont=dict(size=12, color=MUTED),
        ),
    )
    return fig


def interval_chart(estimate, low, high, axis_title, formatter, tickformat="", tickprefix=""):
    """Keep the dot and the two ends of the 95% confidence interval visible."""
    limits = [0, estimate, low, high]
    span = max(max(limits) - min(limits), 0.01)
    padding = span * 0.20
    left, right = min(limits) - padding, max(limits) + padding
    color = TREATMENT if low > 0 else "#BA654B" if high < 0 else "#748195"

    fig = go.Figure()
    fig.add_vline(x=0, line_dash="dash", line_color="#A5B5D2", line_width=1.5)
    fig.add_trace(go.Scatter(
        x=[low, high], y=[0, 0], mode="lines+markers",
        line=dict(color=color, width=5),
        marker=dict(symbol="line-ns-open", size=16, color=color,
                    line=dict(width=2, color=color)),
        hoverinfo="skip",
    ))
    fig.add_trace(go.Scatter(
        x=[estimate], y=[0], mode="markers",
        marker=dict(size=13, color=INK, line=dict(color="#FFFFFF", width=1.5)),
        hovertemplate=(
            "Estimate: " + formatter(estimate) + "<br>95% confidence range: "
            + formatter(low) + " to " + formatter(high) + "<extra></extra>"
        ),
    ))
    fig.add_annotation(
        x=0, y=0.82, text="No change", font=dict(size=12, color=MUTED),
        showarrow=False, yanchor="top", xanchor="center",
    )
    fig.add_annotation(
        x=estimate, y=0.24, text="<b>Estimate: " + formatter(estimate) + "</b>",
        font=dict(size=16, color=INK), showarrow=False, xanchor="center", yanchor="bottom",
    )
    close = (high - low) < span * 0.24
    for value, ypos in [(low, -0.20), (high, -0.44 if close else -0.20)]:
        fig.add_annotation(
            x=value, y=ypos, text=formatter(value),
            font=dict(size=13, color=INK), showarrow=False,
            xanchor="center", yanchor="top",
        )
    chart_style(fig, 245)
    fig.update_layout(
        margin=dict(l=38, r=38, t=12, b=55),
        xaxis=dict(
            title=axis_title, range=[left, right], tickformat=tickformat, tickprefix=tickprefix,
            showgrid=True, gridcolor=GRID, zeroline=False, fixedrange=True,
            tickfont=dict(size=12, color=MUTED), nticks=6,
        ),
        yaxis=dict(range=[-0.8, 1], visible=False, fixedrange=True),
    )
    return fig


def show_chart(fig, key):
    st.plotly_chart(
        fig, use_container_width=True, theme=None,
        config=CHART_CONFIG, key=key,
    )


def table(data):
    st.dataframe(pd.DataFrame(data), hide_index=True, use_container_width=True)


def recommendation(results):
    """Use the analysis decision; avoid making a new decision in the UI."""
    text = results["recommendation"]
    if text.startswith("Consider continuing"):
        return "Consider continuing the campaign. Check costs and margins before sending more emails."
    if results["srm"]["flag"]:
        return "Check the experiment first. Investigate the unexpected group sizes before making a decision."
    if text.startswith("Consider stopping"):
        return "Consider stopping or changing the campaign. The results suggest possible harm."
    return text


def relative_note(conversion):
    lift = conversion["relative_lift_pct"]
    if lift is None:
        return "A relative change cannot be calculated from a zero purchase rate."
    return (
        f"The purchase rate was {abs(lift):.2f}% "
        f"{'higher' if lift >= 0 else 'lower'} with the email, compared with no email."
    )


def show_overview(results):
    exp = results["experiment"]
    c = results["conversion"]
    r = results["revenue"]
    v = results["visits"]
    rate_a, rate_b = c["control_rate_pct"], c["treatment_rate_pct"]
    extra = c["absolute_lift_pp"] * 100

    st.header("Campaign at a glance")
    st.write(
        "We compare customers who were assigned no email with customers "
        "who were assigned a menswear email. Purchases were tracked for two weeks."
    )

    metrics([
        ("Customers tested", f"{exp['analysis_customers']:,}"),
        ("Purchase rate (email)", f"{rate_b:.2f}%"),
        ("Extra buyers / 10k", f"{extra:+.0f}"),
        ("Est. extra revenue", signed_money(r["estimated_incremental_revenue_usd"], 0)),
    ])
    st.caption(
        "A/B comparison only · extra buyers per 10,000 customers · estimated revenue before costs."
    )
    st.markdown(
        f"**Main finding:** The purchase rate was {rate_a:.2f}% without email and "
        f"{rate_b:.2f}% with email. {relative_note(c)}"
    )

    left, right = st.columns([1.45, 1], gap="medium")
    with left:
        st.markdown("#### Which group bought more?")
        show_chart(
            comparison_chart(
                [rate_a, rate_b], [f"{rate_a:.2f}%", f"{rate_b:.2f}%"],
                "Purchase rate", suffix="%", height=230,
            ),
            "overview_purchase",
        )
        st.caption(
            f"About {rate_a * 100:,.0f} buyers per 10,000 without email, "
            f"compared with {rate_b * 100:,.0f} with email."
        )
    with right:
        st.markdown("#### What does this mean for the business?")
        st.metric(
            "Estimated change in buyers in group B",
            f"{c['estimated_incremental_conversions']:+.0f}",
            border=True,
        )
        st.markdown("**Recommendation:** " + recommendation(results))
        st.caption("Revenue is not profit. Costs and margins are not available.")

    st.markdown("#### Who was included in the test?")
    table({
        "Metric": ["Customers", "Buyers", "Purchase rate", "Website visit rate", "Revenue per customer"],
        "No email (A)": [
            f"{exp['control_customers']:,}", f"{exp['control_conversions']:,}",
            f"{rate_a:.2f}%", f"{v['control_rate_pct']:.2f}%",
            money(r["control_per_customer_usd"]),
        ],
        "Menswear email (B)": [
            f"{exp['treatment_customers']:,}", f"{exp['treatment_conversions']:,}",
            f"{rate_b:.2f}%", f"{v['treatment_rate_pct']:.2f}%",
            money(r["treatment_per_customer_usd"]),
        ],
    })
    st.caption(
        "The womenswear email group is not part of this comparison. "
        "Revenue and visits are secondary measures."
    )
    st.write("Explore Conversion, Revenue and Evaluation for the supporting results.")


def show_conversion(results):
    exp = results["experiment"]
    c = results["conversion"]
    v = results["visits"]
    rate_a, rate_b = c["control_rate_pct"], c["treatment_rate_pct"]
    extra = c["absolute_lift_pp"] * 100
    low, high = [value * 100 for value in c["ci_95_pp"]]

    st.header("Did the email lead to more purchases?")
    st.write("The purchase rate is the share of all assigned customers who bought something.")

    metrics([
        ("No email (A)", f"{rate_a:.2f}%"),
        ("Menswear email (B)", f"{rate_b:.2f}%"),
        ("Relative change", f"{c['relative_lift_pct']:+.2f}%" if c["relative_lift_pct"] is not None else "N/A"),
        ("Extra buyers / 10k", f"{extra:+.0f}"),
    ])
    st.caption("Relative change compares the increase with the original purchase rate.")

    st.markdown("#### Purchase rate by group")
    show_chart(
        comparison_chart(
            [rate_a, rate_b], [f"{rate_a:.2f}%", f"{rate_b:.2f}%"],
            "Customers who bought", suffix="%",
        ),
        "conversion_rates",
    )
    st.write(
        f"About **{rate_a * 100:,.0f} buyers per 10,000** without the email, "
        f"compared with **{rate_b * 100:,.0f}** with the email. {relative_note(c)}"
    )

    st.markdown("#### How many extra buyers could we expect?")
    show_chart(
        interval_chart(
            extra, low, high, "Change in buyers per 10,000 customers",
            lambda value: f"{value:+.0f}", ".0f",
        ),
        "conversion_interval",
    )
    st.write(
        f"The dot is the estimate: **{extra:+.0f} buyers per 10,000**. "
        f"The line shows the 95% confidence range, from **{low:+.0f} to {high:+.0f}**."
    )
    if low > 0:
        st.write("The whole range is above zero, so the results support an increase in purchases.")
    elif high < 0:
        st.write("The whole range is below zero, suggesting fewer purchases.")
    else:
        st.write("The range includes zero, so no change is still possible.")

    total = c["estimated_incremental_conversions"]
    st.markdown(
        f"**Business impact:** about {abs(total):.0f} estimated "
        f"{'extra' if total >= 0 else 'fewer'} buyers among the "
        f"{exp['treatment_customers']:,} customers assigned to the email."
    )

    st.markdown("#### Did more people visit the website?")
    metrics([
        ("No email (A)", f"{v['control_rate_pct']:.2f}%"),
        ("Menswear email (B)", f"{v['treatment_rate_pct']:.2f}%"),
        ("Difference", f"{v['difference_pp']:+.2f} pp"),
    ])
    st.caption("Website visits are a secondary measure. The main test is about purchases.")


def show_revenue(results):
    exp = results["experiment"]
    r = results["revenue"]
    a, b = r["control_per_customer_usd"], r["treatment_per_customer_usd"]
    difference = r["difference_per_customer_usd"]
    low, high = r["ci_95_per_customer_usd"]
    total_low, total_high = r["incremental_revenue_ci_95_usd"]
    total = r["estimated_incremental_revenue_usd"]

    st.header("Did the email bring in more revenue?")
    st.write("We compare average revenue across all assigned customers, including those who spent nothing.")

    metrics([
        ("Revenue/customer (A)", money(a)),
        ("Revenue/customer (B)", money(b)),
        ("Change per customer", signed_money(difference)),
        ("Est. extra revenue", signed_money(total, 0)),
    ])
    st.caption("All amounts are in US dollars. Revenue is not profit.")

    st.markdown("#### Average revenue per customer")
    show_chart(
        comparison_chart([a, b], [money(a), money(b)], "Revenue per customer (USD)", prefix="$"),
        "revenue_rates",
    )
    st.write(
        f"On average, each customer brought in USD {a:.2f} without the email "
        f"and USD {b:.2f} with the email."
    )

    st.markdown("#### How uncertain is the revenue improvement?")
    show_chart(
        interval_chart(
            difference, low, high, "Change in revenue per customer (USD)",
            signed_money, ".2f", "$",
        ),
        "revenue_interval",
    )
    st.write(
        f"Our estimate is **USD {difference:+.2f} per customer**. "
        f"The 95% confidence range is USD {low:+.2f} to USD {high:+.2f}."
    )

    st.markdown("#### What does this mean for group B?")
    metrics([
        ("Estimated revenue change", signed_money(total, 0)),
        ("95% range — lower end", money(total_low, 0)),
        ("95% range — upper end", money(total_high, 0)),
    ])
    st.write(
        f"This is an estimate for the {exp['treatment_customers']:,} customers in the email group, "
        "not directly observed additional sales."
    )
    st.info("Revenue is a secondary result. We do not have campaign costs or margins, so we cannot calculate profit or ROI.")


def show_evaluation(results):
    exp = results["experiment"]
    srm = results["srm"]
    plan = results["planning"]
    c = results["conversion"]
    quality_ok = results["data_quality"]["customer_level_checks_passed"]

    st.header("Can we trust the results?")
    st.write("These checks help us decide if the comparison is reliable.")

    metrics([
        ("Data quality", "Passed" if quality_ok else "Review"),
        ("Group sizes", "Review" if srm["flag"] else "No warning"),
        ("Example sample size", "Enough" if plan["both_groups_meet_requirement"] else "Too small"),
        ("Purchase result", "Significant" if c["reject_null"] else "Inconclusive"),
    ])

    st.markdown("#### How were the customers divided?")
    names = {
        "No E-Mail": "No email (A)",
        "Mens E-Mail": "Menswear email (B)",
        "Womens E-Mail": "Womenswear email (not compared)",
    }
    groups = srm["original_group_order"]
    counts = srm["all_groups"]["observed"]
    table({
        "Group": [names.get(group, group) for group in groups],
        "Customers": [f"{count:,}" for count in counts],
        "Share": [f"{count / exp['original_customers']:.2%}" for count in counts],
    })
    if srm["flag"]:
        st.warning("The allocation check found unusual group sizes. Investigate before deciding.")
    else:
        st.write("The group sizes look normal. There was no warning from the allocation check.")
    st.caption(
        "The earlier EDA found similar measured customer characteristics before the email. "
        "These checks cannot prove the original assignment process was perfect."
    )

    st.markdown("#### Did we have enough customers?")
    metrics([
        ("Required per group", f"{plan['required_per_group']:,}"),
        ("No email (A)", f"{exp['control_customers']:,}"),
        ("Menswear email (B)", f"{exp['treatment_customers']:,}"),
    ])
    st.write(
        f"For a future test, we assumed a {plan['assumed_baseline_pct']:.1f}% purchase rate, "
        f"a {plan['mde_pp']:.1f} percentage point improvement and {plan['target_power']:.0%} power. "
        "These are planning assumptions, not the actual power of the historical test."
    )
    if plan["both_groups_meet_requirement"]:
        st.caption("Both groups exceed the example sample size.")
    else:
        st.caption("At least one group is below the example sample size.")

    st.markdown("#### Could the difference be due to chance?")
    if c["reject_null"]:
        st.write(
            "The purchase rates are statistically different at our chosen threshold. "
            "A difference this large would be unusual if both groups had the same real purchase rate."
        )
    else:
        st.write(
            "There is not enough statistical evidence to say the rates differ. "
            "This does not prove that the email had no effect."
        )

    with st.expander("View statistical test results"):
        table({
            "Measure": [
                "Original three-group allocation p-value", "A/B allocation p-value",
                "Conversion test", "Conversion p-value", "Significance level",
                "Conversion difference", "95% conversion confidence interval",
                "Revenue bootstrap resamples",
            ],
            "Result": [
                f"{srm['all_groups']['p_value']:.6f}", f"{srm['selected_pair']['p_value']:.6f}",
                c["test"], f"{c['p_value']:.6g}", f"{plan['alpha']:.0%}",
                f"{c['absolute_lift_pp']:+.3f} pp",
                f"{c['ci_95_pp'][0]:+.3f} to {c['ci_95_pp'][1]:+.3f} pp",
                f"{results['revenue']['bootstrap_resamples']:,}",
            ],
        })
        st.caption(
            "A p-value describes how unusual the result would be if both groups had the same rate. "
            "It is not the probability that the result is wrong."
        )

    with st.expander("Important limitations"):
        st.markdown(
            "- This is an analysis of an existing two-week experiment, not a live test.\n"
            "- Original customer IDs, assignment logs, email delivery and unsubscribes are unavailable.\n"
            "- Revenue and website visits are exploratory results.\n"
            "- Campaign costs and product margins are unavailable.\n"
            "- Future campaigns or different customers may give different results."
        )


def main():
    st.set_page_config(
        page_title="E-commerce Campaign A/B Testing",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    st.markdown(STYLE, unsafe_allow_html=True)

    try:
        results = load_results()
    except (OSError, ValueError, TypeError, KeyError) as error:
        st.error("We couldn't read the experiment results. Run the A/B testing script first.")
        st.code("python src/ab_testing.py", language="bash")
        st.caption(f"File: {RESULTS_PATH.name}. Details: {error}")
        st.stop()

    page = sidebar(results)
    hero(compact=page != "Overview")

    pages = {
        "Overview": show_overview,
        "Conversion": show_conversion,
        "Revenue": show_revenue,
        "Evaluation": show_evaluation,
    }
    pages[page](results)

    st.divider()
    st.caption(
        "Data source: [Hillstrom email experiment]"
        "(https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html)"
        " · Saved experiment results · No live campaign monitoring."
    )


if __name__ == "__main__":
    main()
