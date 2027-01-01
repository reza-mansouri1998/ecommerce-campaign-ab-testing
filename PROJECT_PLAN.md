# Project plan

## Goal

Find out whether a promotional email leads to more purchases and revenue. Use a real A/B test to decide whether the campaign is worth continuing.

## Business questions

- Does the email increase the conversion rate?
- Does it generate more revenue per customer?
- Is the difference statistically reliable and large enough to matter?
- Should the company continue, stop or collect more evidence?

## Data and scope

The [Hillstrom dataset](https://www.tensorflow.org/datasets/catalog/hillstrom) contains 64,000 customers from a randomized email experiment. The main comparison uses the no-email and menswear-email groups (42,613 customers). The womenswear-email group is excluded from the main comparison by design.

This project uses one dataset and focuses on A/B testing, not predictive modeling. See [the experiment plan](reports/experiment_plan.md) for the statistical methods.

## Tools

Python 3.12, Pandas, NumPy, DuckDB, SQL, dbt, SciPy, Statsmodels, Plotly, Streamlit, Jupyter, Pytest, Git and GitHub Actions.

## Project stages

| Phase | Work |
| --- | --- |
| 0 | Set up the project and define the experiment analysis plan. |
| 1 | Load, clean and validate the data using Python, SQL and dbt. |
| 2 | Explore customer characteristics and check the experimental groups. |
| 3 | Analyze conversion, revenue, uncertainty and business impact. |
| 4 | Build a simple Streamlit dashboard. |
| 5 | Test calculations and automate checks with GitHub Actions. |
| 6 | Review the results and write the final documentation. |

## Final deliverables

A reproducible data pipeline, A/B testing report, dashboard and screenshots, automated tests, and a README with setup instructions and a business recommendation.

Keep the raw CSV unchanged and out of GitHub. Report only verified results.
