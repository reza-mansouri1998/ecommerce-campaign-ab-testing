# E-commerce Marketing Campaign Effectiveness — A/B Testing

[![Python tests](https://github.com/reza-mansouri1998/ecommerce-campaign-ab-testing/actions/workflows/ci.yml/badge.svg)](https://github.com/reza-mansouri1998/ecommerce-campaign-ab-testing/actions/workflows/ci.yml)

**[Open the live Streamlit dashboard](https://ecommerce-campaign-ab-testing.streamlit.app/)**

An end-to-end data analytics project that uses a real e-commerce experiment to measure whether sending a marketing email increases purchases and revenue.

## Overview

### The business problem

Imagine an online retailer sends a promotional email to thousands of customers. Over the next two weeks, some of them visit the website and make a purchase. The marketing team sees the sales, but there is a problem: some of those customers might have bought something even if they had never received the email.

Looking at sales after a campaign is not enough to know whether the campaign actually worked. Without a fair comparison, a business may keep spending money on campaigns that generate little additional value, or stop campaigns that are genuinely effective.

In this project, I use **A/B testing** to answer that question. I compare two randomly assigned groups of existing customers:

- **Group A (control):** Customers assigned no marketing email.
- **Group B (treatment):** Customers assigned a menswear marketing email.

I measure how their purchase rates, website visits and spending differ during the same two-week period.

The goal is not just to find a difference between the groups. It is to understand how much additional business the email generated, how reliable the result is, and whether the campaign is worth continuing.

### How this project can help a business

| Business question | What the analysis provides |
| --- | --- |
| Did the email lead to more purchases? | A comparison with customers who were not assigned an email. |
| How much did the campaign improve sales? | An estimate of extra buyers and revenue attributable to the email. |
| Is the result reliable? | Data quality checks, group balance checks, statistical tests and confidence intervals. |
| Should we continue the campaign? | Evidence to support a decision, alongside the cost and profitability checks still needed. |
| How many customers do we need for our next experiment? | An example sample-size calculation for planning a future test. |

This workflow is useful for e-commerce, digital marketing and customer relationship management (CRM) teams. It can also be adapted to other randomized experiments, such as testing promotional offers, website changes or different email campaigns.

## Dataset

I used the [Hillstrom email experiment](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html), published by Kevin Hillstrom in 2008 as part of the MineThatData E-Mail Analytics and Data Mining Challenge.

The dataset contains **64,000 customers** who had purchased from a retailer during the previous 12 months. Customers were randomly assigned to one of three groups, and their website visits, purchases and spending were recorded over the following two weeks.

| Original experiment group | Customers | Role in this project |
| --- | ---: | --- |
| No E-Mail | 21,306 | Group A — control |
| Mens E-Mail | 21,307 | Group B — treatment |
| Womens E-Mail | 21,387 | Not included in the main comparison |
| **Total** | **64,000** | **42,613 customers in the A/B analysis** |

I focus on the menswear email versus no email to keep the project centered on one clear business question. The womenswear group is excluded from the main comparison by design, not because of its results.

### Why I chose this dataset

- It comes from a real randomized marketing experiment, rather than a simulated A/B test.
- It includes a no-email control group, which helps separate the impact of the campaign from purchases that would have happened anyway.
- It contains customer purchase history, allowing me to check whether the groups were similar before the campaign.
- It provides actual purchase and spending outcomes, not only website visits.
- Many customers did not buy anything. This makes the analysis more realistic: a business needs to consider the revenue from all assigned customers, including those who spent nothing.

### What the data contains

Each row represents one customer record. The original dataset has 12 columns.

| Column | Meaning |
| --- | --- |
| `recency` | Months since the customer's last purchase. |
| `history_segment` | Previous spending category. |
| `history` | Amount spent in the previous 12 months (USD). |
| `mens` | Whether the customer previously bought menswear. |
| `womens` | Whether the customer previously bought womenswear. |
| `zip_code` | Area category, such as urban, suburban or rural, rather than an actual postal code. |
| `newbie` | Whether the customer was acquired in the previous 12 months. |
| `channel` | Previous shopping channel, such as web, phone or multiple channels. |
| `segment` | The email group to which the customer was assigned. |
| `visit` | Whether the customer visited the website during the experiment. |
| `conversion` | Whether the customer made a purchase during the experiment. |
| `spend` | Amount spent during the experiment (USD). |

**Main metric:** Purchase rate — the percentage of all assigned customers who made a purchase.

**Secondary metrics:** Website visit rate and average revenue per assigned customer, including those who spent nothing.

## Results

| Metric | No email (A) | Menswear email (B) | Change (B − A) |
| --- | ---: | ---: | ---: |
| Customers | 21,306 | 21,307 | — |
| Buyers | 122 | 267 | — |
| Purchase rate | 0.57% | 1.25% | +0.681 percentage points |
| Website visit rate | 10.62% | 18.28% | +7.66 percentage points |
| Average revenue per customer | $0.65 | $1.42 | +$0.77 |

### What these numbers mean

- **More purchases:** For every 10,000 customers, about 57 bought something without the email, compared with 125 in the email group. That is an estimated **68 extra buyers per 10,000 customers**. The purchase rate was about 119% higher in the email group.
- **Reliable purchase result:** The estimated difference is positive, with a 95% confidence interval of about 50 to 86 extra buyers per 10,000. The result is statistically significant (p-value = 1.52 × 10⁻¹³).
- **Additional revenue:** The estimated extra revenue for the 21,307 customers in group B is **$16,403 before costs**, with a 95% bootstrap confidence interval of about $10,321 to $22,698.
- **More website visits:** The email group also visited the website more often. Visits and revenue are secondary, exploratory findings.

### Business recommendation

The results support considering the menswear email campaign for continued use. Based on the A/B comparison, I estimate that the campaign led to about **145 extra buyers** in the email group.

However, additional revenue does not automatically mean additional profit. Before sending the email to a larger audience, the business should check campaign costs, product margins and whether the campaign remains effective with other customers.

The dataset does not contain those costs or margins, so I cannot calculate profit or return on investment (ROI).

For more details, see the [experiment plan](reports/experiment_plan.md) and [full results report](reports/results.md).

## Live dashboard

**[View the dashboard online](https://ecommerce-campaign-ab-testing.streamlit.app/)**

I built a Streamlit dashboard to make the experiment understandable without needing a background in statistics. It includes a short explanation below the charts and results so users can understand what the numbers mean for the business.

| Page | What it shows |
| --- | --- |
| Overview | Main results, customer groups and business recommendation. |
| Conversion | Purchase rates, website visits and estimated extra buyers. |
| Revenue | Average revenue per customer, extra revenue and uncertainty. |
| Evaluation | Data quality, group allocation, example sample size and statistical results. |

![Dashboard overview](assets/Screenshot%202027-01-01%20182909.png)

[View all dashboard screenshots](assets/)

The dashboard is available online, but it displays saved results from a historical experiment. It does not monitor a live marketing campaign.

## Project workflow

```mermaid
flowchart TD
    CSV[("Hillstrom dataset<br/>64,000 customers")]:::data
    LOAD("Load data<br/>Python + DuckDB"):::engineering
    DBT("Prepare the A/B dataset<br/>SQL + dbt"):::engineering
    EDA("Explore the customer groups<br/>Jupyter notebook"):::analysis
    AB("Measure the campaign impact<br/>A/B testing"):::analysis
    JSON[("Saved analysis results<br/>JSON")]:::output
    REPORT("Business report<br/>Findings and recommendation"):::output
    DASH("Streamlit dashboard<br/>Interactive charts"):::output
    DQ("Data validation<br/>26 dbt tests"):::quality
    QA("Automated testing<br/>37 Python tests + GitHub Actions"):::quality

    CSV --> LOAD --> DBT
    DBT -->|42,613 customers in groups A and B| EDA
    EDA --> AB
    AB --> JSON --> DASH
    AB --> REPORT
    DBT -.-> DQ
    AB -.-> QA

    classDef data fill:#E2E8F0,stroke:#64748B,color:#0F172A,stroke-width:1.5px;
    classDef engineering fill:#DBEAFE,stroke:#3B82F6,color:#1E3A5F,stroke-width:1.5px;
    classDef analysis fill:#EDE9FE,stroke:#8B5CF6,color:#3B1A72,stroke-width:1.5px;
    classDef output fill:#DCFCE7,stroke:#16A34A,color:#14532D,stroke-width:1.5px;
    classDef quality fill:#FFEDD5,stroke:#D97706,color:#78350F,stroke-width:1.5px,stroke-dasharray:4 3;
```

The solid arrows follow the data from the original CSV to the final business results. The dashed arrows show the checks that support the analysis.

**Explore the workflow:** Expand any stage below to understand what happens and open its files.

<details>
<summary><b>Data ingestion — from raw CSV to DuckDB</b></summary>

The original dataset is checked for its expected file checksum and structure before being loaded into DuckDB.

- [ingest.py](src/ingest.py)

</details>

<details>
<summary><b>Data preparation — SQL models and validation</b></summary>

dbt standardizes the customer records, selects the two experimental groups and runs 26 data quality tests.

- [Staging model](dbt/models/staging/stg_hillstrom.sql)
- [A/B dataset model](dbt/models/marts/ab_test_customers.sql)
- [Data quality tests](dbt/tests/)

</details>

<details>
<summary><b>Exploratory analysis — understand the customer groups</b></summary>

The EDA notebook explores the data, identifies unusual values and checks whether the groups have similar customer characteristics before the campaign.

- [eda.ipynb](notebooks/eda.ipynb)

</details>

<details>
<summary><b>A/B testing — did the email make a difference?</b></summary>

The analysis checks group allocation, calculates an example sample size, compares purchase rates and estimates additional revenue.

- [Experiment plan](reports/experiment_plan.md)
- [ab_testing.ipynb](notebooks/ab_testing.ipynb)
- [ab_testing.py](src/ab_testing.py)

</details>

<details>
<summary><b>Business results — report and dashboard</b></summary>

The results are saved in JSON and presented in a report and a dashboard to help the business understand the findings.

- [Results report](reports/results.md)
- [Saved results](app/ab_test_results.json)
- [Dashboard code](app/dashboard.py)
- [Open the live dashboard](https://ecommerce-campaign-ab-testing.streamlit.app/)

</details>

<details>
<summary><b>Testing and automation — check the analysis code</b></summary>

The 37 Python tests check the analysis functions and their output. GitHub Actions runs the tests automatically.

- [Python tests](tests/test_ab_testing.py)
- [GitHub Actions workflow](.github/workflows/ci.yml)

</details>

### Statistical methods and quality checks

| Method | Why it is used |
| --- | --- |
| Group balance and sample ratio mismatch (SRM) checks | Check whether measured customer characteristics and group sizes look reasonable. No allocation warning was found. |
| Sample-size calculation | Plan a future test using a 1% baseline purchase rate, a minimum difference of 0.3 percentage points and 80% power. The example requires 19,744 customers per group. |
| Two-proportion z-test | Test whether the purchase rates differ, using a 5% significance level. The implementation uses Fisher's exact test for small expected counts. |
| 95% Newcombe confidence interval | Estimate a range for the purchase-rate difference, rather than relying on a single number. |
| Bootstrap (10,000 resamples) | Estimate uncertainty in revenue differences, including zero-spending customers. |

The sample-size calculation is an example of future experiment planning, not the original experiment's design or a calculation of its actual power.

**Validation:** All 26 dbt data quality tests and 37 Python tests passed during development. The Python tests include a temporary-database integration test and do not require the original dataset.

## Project structure

The tree below lists the files tracked in Git, with a short description of each. The dashboard screenshots are grouped under `assets/`.

```text
ecommerce-campaign-ab-testing/
├── .github/                                      # GitHub automation
│   └── workflows/                                # Continuous integration workflows
│       └── ci.yml                                # Installs dependencies and runs Python tests
├── .streamlit/                                   # Streamlit settings
│   └── config.toml                               # Dashboard theme and configuration
├── app/                                          # Interactive dashboard
│   ├── ab_test_results.json                      # Saved aggregate results for cloud deployment
│   └── dashboard.py                              # Streamlit dashboard application
├── assets/                                       # Dashboard screenshots (12 PNG files)
├── dbt/                                          # SQL transformations and validation
│   ├── models/                                   # dbt data models
│   │   ├── marts/                                # Analysis-ready data
│   │   │   └── ab_test_customers.sql              # Customer-level A/B dataset
│   │   ├── staging/                              # Standardized source data
│   │   │   ├── sources.yml                       # Raw data source definition
│   │   │   └── stg_hillstrom.sql                  # Cleans and standardizes customer records
│   │   └── schema.yml                            # Model descriptions and data quality tests
│   ├── tests/                                    # Custom SQL tests
│   │   ├── preserve_customer_records.sql         # Checks that customer records are preserved
│   │   └── valid_customer_values.sql             # Checks valid customer values
│   ├── dbt_project.yml                           # dbt project configuration
│   └── profiles.yml                              # DuckDB connection settings
├── notebooks/                                    # Analysis and visual explanations
│   ├── ab_testing.ipynb                          # Statistical analysis and business interpretation
│   └── eda.ipynb                                 # Exploratory analysis and group balance checks
├── reports/                                      # Experiment documentation
│   ├── experiment_plan.md                        # Hypotheses, metrics and analysis plan
│   └── results.md                                # Findings, recommendation and limitations
├── src/                                          # Reusable Python code
│   ├── ab_testing.py                             # A/B analysis and JSON results export
│   └── ingest.py                                 # CSV ingestion and validation
├── tests/                                        # Automated Python tests
│   └── test_ab_testing.py                        # Unit and integration tests
├── .gitignore                                    # Files excluded from Git
├── PROJECT_PLAN.md                               # Project scope and roadmap
├── PROJECT_STATUS.md                             # Progress through each project phase
├── README.md                                     # Project documentation
└── requirements.txt                              # Pinned Python dependencies
```

### Local files and generated folders

These are used during local development but are not tracked in Git:

```text
ecommerce-campaign-ab-testing/
├── data/                                         # Local experiment data
│   ├── raw/                                      # Original dataset
│   │   └── hillstrom.csv                         # Downloaded, unchanged source file
│   └── processed/                                # Generated analysis files
│       ├── analytics.duckdb                       # Local DuckDB database
│       └── ab_test_results.json                  # Results generated by the analysis
├── dbt/
│   ├── logs/                                     # dbt execution logs
│   ├── target/                                   # Compiled SQL and dbt artifacts
│   ├── dbt_packages/                             # Downloaded dbt packages, if needed
│   └── .user.yml                                 # Generated dbt user settings
└── venv/ or .venv/                                # Local Python environment
```

Python caches, Jupyter checkpoints, Pytest caches and local environment files are also ignored.

## How to run the project

### 1. Set up the environment

Requirements: Python 3.12 and Git.

```bash
git clone https://github.com/reza-mansouri1998/ecommerce-campaign-ab-testing.git
cd ecommerce-campaign-ab-testing
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

### 2. Quick start: run the dashboard

```bash
python -m streamlit run app/dashboard.py
```

Open the local URL shown in your terminal (usually http://localhost:8501).

You do not need to download the dataset or rebuild the database just to view the dashboard. The repository includes saved aggregate results in `app/ab_test_results.json`.

### 3. Reproduce the full analysis (optional)

#### Download the dataset

Obtain the original file, `Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv`, from the [original challenge](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html) or a [public copy](https://github.com/W-Tran/uplift-modelling/blob/master/data/hillstrom/Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv).

Create the `data/raw/` folder and save the CSV as:

```text
data/raw/hillstrom.csv
```

Do not edit or resave the contents of the CSV. Use a copy only if its SHA-256 checksum matches the expected value:

```text
0e5893329d8b93cefecc571777672028290ab69865718020c78c7284f291aece
```

The ingestion script checks this automatically. The raw dataset is not included in the repository.

#### Prepare and validate the data

From the project root, run:

```bash
python src/ingest.py
cd dbt
dbt run --profiles-dir .
dbt test --profiles-dir .
cd ..
```

This creates the local DuckDB database and prepares the SQL models used in the analysis.

#### Explore the data

Open these notebooks using the same Python environment in VS Code or Jupyter:

- [eda.ipynb](notebooks/eda.ipynb) — data exploration and group balance.
- [ab_testing.ipynb](notebooks/ab_testing.ipynb) — statistical tests, graphs and interpretations.

#### Run the reusable A/B testing script

```bash
python src/ab_testing.py
```

This saves the calculated results to `data/processed/ab_test_results.json`. The dashboard uses the local results when available and otherwise reads the committed snapshot.

Start the dashboard again to explore the generated results:

```bash
python -m streamlit run app/dashboard.py
```

### 4. Run automated tests

```bash
python -m pytest tests/ -v
```

These tests do not require the original dataset. The GitHub Actions workflow also runs the Python tests automatically.

## Tools and technologies

| Area | Tools |
| --- | --- |
| Programming and data analysis | Python, Pandas, NumPy |
| Data engineering | DuckDB, SQL, dbt |
| Statistical analysis | SciPy, Statsmodels |
| Visualization and notebooks | Plotly, Jupyter |
| Dashboard | Streamlit |
| Testing and automation | Pytest, GitHub Actions |

## Limitations

- This is a historical experiment from 2008, with a two-week observation period. The results may not generalize to other retailers, customers or time periods.
- The analysis only compares the menswear email with no email. It does not identify the best email out of all possible campaigns.
- Original customer identifiers, assignment logs, email delivery records and unsubscribes are unavailable. Group balance checks are useful but cannot prove the original assignment process was perfect.
- Revenue and website visits are exploratory secondary outcomes.
- The dataset does not include campaign costs or product margins, so profit and ROI cannot be calculated.

The project demonstrates how to turn experiment data into a business decision supported by evidence, while clearly separating what the data shows from what still needs to be checked.
