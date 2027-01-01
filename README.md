# E-commerce Marketing Campaign Effectiveness — A/B Testing

[![Python tests](https://github.com/reza-mansouri1998/ecommerce-campaign-ab-testing/actions/workflows/ci.yml/badge.svg)](https://github.com/reza-mansouri1998/ecommerce-campaign-ab-testing/actions/workflows/ci.yml)

## Overview

Can a promotional email bring in more customers and revenue?

This project analyzes a real two-week email experiment using the Hillstrom dataset. I compare customers assigned to the menswear email with customers assigned no email, and use the results to decide whether the campaign is worth continuing.

## Results

| Metric | No email (A) | Menswear email (B) |
| --- | ---: | ---: |
| Customers | 21,306 | 21,307 |
| Buyers | 122 | 267 |
| Purchase rate | 0.57% | 1.25% |
| Website visit rate | 10.62% | 18.28% |
| Revenue per customer | $0.65 | $1.42 |

The email increased the purchase rate by 0.681 percentage points (+118.84% relative to group A). That is about **68 extra buyers per 10,000 customers** (95% confidence interval: 50–86).

Estimated extra revenue for the email group was **$16,403** before costs. The purchase result was statistically significant (p-value = 1.52e-13).

**Recommendation:** Consider continuing the campaign, but check costs and profit margins before scaling. Revenue and website visits are secondary results. The dataset does not allow us to calculate profit or ROI.

[Full results](reports/results.md) · [Experiment plan](reports/experiment_plan.md)

## Dashboard

The Streamlit dashboard presents the results in four pages: Overview, Conversion, Revenue and Evaluation. It reads saved experiment results, not live campaign data.

![Dashboard overview](assets/Screenshot%202027-01-01%20182909.png)

[More dashboard screenshots](assets/)

## Project workflow

CSV → Python and DuckDB → dbt → Exploratory analysis → A/B testing → Streamlit dashboard

- **Data engineering:** Load the original CSV, clean it with SQL and check data quality.
- **Analysis:** Explore the groups, check their balance and test the difference in purchase rates. Estimate revenue impact with bootstrapping.
- **Testing:** 26 dbt data quality tests and 37 Python tests passed. GitHub Actions runs the Python tests automatically.

## Dataset

The [Hillstrom email experiment](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html) by Kevin Hillstrom (2008) includes 64,000 customers. The main comparison uses 42,613 customers; the womenswear email group is excluded by design.

Obtain the original file, `Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv`, from the [original challenge](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html) or a [public copy](https://github.com/W-Tran/uplift-modelling/blob/master/data/hillstrom/Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv). Save it without changing its contents as `data/raw/hillstrom.csv`.

Use the downloaded file only if its SHA-256 matches the value below. The ingestion script checks this automatically:

`0e5893329d8b93cefecc571777672028290ab69865718020c78c7284f291aece`

The raw dataset and generated files are not included in the repository. No TensorFlow installation is needed.

## How to run the project

Use Python 3.12 and Git.

### 1. Set up the environment

```bash
git clone https://github.com/reza-mansouri1998/ecommerce-campaign-ab-testing.git
cd ecommerce-campaign-ab-testing
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.\.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

```bash
python -m pip install -r requirements.txt
python -m pip check
```

### 2. Prepare and validate the data

Create the `data/raw/` folder and put the original CSV there as described above.

```bash
python src/ingest.py
cd dbt
dbt run --profiles-dir .
dbt test --profiles-dir .
cd ..
```

### 3. Run the A/B analysis

```bash
python src/ab_testing.py
```

This saves the results to `data/processed/ab_test_results.json`.

Explore the [EDA notebook](notebooks/eda.ipynb) and [A/B testing notebook](notebooks/ab_testing.ipynb) using the same Python environment.

### 4. Start the dashboard

```bash
python -m streamlit run app/dashboard.py
```

### 5. Run the Python tests

```bash
python -m pytest tests/ -v
```

These tests do not need the original dataset.

## Project structure

| Folder | Contents |
| --- | --- |
| `src/` | Data ingestion and statistical analysis |
| `dbt/` | SQL models and data quality tests |
| `notebooks/` | Exploratory analysis and A/B testing |
| `app/` | Streamlit dashboard |
| `reports/` | Experiment plan and results |
| `tests/` | Python tests |
| `assets/` | Dashboard screenshots |
| `.github/workflows/` | Automated testing |

**Tools:** Python, Pandas, NumPy, DuckDB, SQL, dbt, SciPy, Statsmodels, Plotly, Streamlit, Jupyter, Pytest and GitHub Actions.
