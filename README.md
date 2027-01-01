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

### Statistical methodology and formulas

| Method | Why it is used |
| --- | --- |
| Standardized mean difference (SMD) | Check whether measured customer characteristics were similar before the campaign. |
| Sample ratio mismatch (SRM) | Check whether group sizes match the expected allocation. |
| Sample-size calculation | Estimate how many customers a future experiment needs. |
| Two-proportion z-test | Test whether purchase rates differ. |
| 95% Newcombe confidence interval | Estimate a range for the purchase-rate difference. |
| Bootstrap (10,000 resamples) | Estimate uncertainty in revenue differences, including zero-spending customers. |

**Explore the mathematics:** Expand a section to see how each method works, how it is implemented, and what the calculated result means.

Throughout the analysis, A is the no-email group and B is the menswear email group. For group $g$, $n_g$ is the number of assigned customers, $k_g$ is the number of buyers, and $\hat p_g=k_g/n_g$ is the observed purchase proportion. All differences are calculated as B minus A.

<details>
<summary><b>1. Exploratory analysis — standardized mean difference (SMD)</b></summary>

Before examining campaign outcomes, I compare the groups' pre-campaign characteristics, such as historical spending and recency.

```math
\mathrm{SMD}=
\frac{\bar x_B-\bar x_A}
{\sqrt{(s_A^2+s_B^2)/2}}
```

Here, $\bar x_g$ is the mean of a characteristic in group $g$, and $s_g^2$ is its sample variance (using denominator $n_g-1$). For binary variables and individual categories, I use 0/1 indicators so their means represent proportions.

I compare the absolute SMD with 0.10, a rough threshold for reviewing possible imbalance.

**Result:** The largest absolute SMD was 0.016. None of the measured characteristics crossed the 0.10 threshold.

**Meaning:** Measured customer characteristics look similar before the campaign. This is reassuring, but does not prove that the original random assignment was valid.

Implementation: [Exploratory analysis notebook](notebooks/eda.ipynb).

</details>

<details>
<summary><b>2. Group allocation — sample ratio mismatch (SRM)</b></summary>

The chi-square goodness-of-fit test compares the observed customer counts with the counts expected under equal allocation.

```math
E_i=\frac{N}{m},\qquad
\chi^2=\sum_{i=1}^{m}\frac{(O_i-E_i)^2}{E_i},
\qquad df=m-1
```

- $N$: total number of customers in the allocation being checked.
- $m$: number of groups.
- $O_i$: observed customer count for group $i$.
- $E_i$: expected customer count for group $i$.

An SRM warning is raised if the chi-square p-value is below 0.05. I check both the original three groups and the selected A/B pair.

| Allocation check | Chi-square statistic | p-value | Result |
| --- | ---: | ---: | --- |
| All three groups | 0.202531 | 0.903693 | No warning |
| Groups A and B | 0.0000235 | 0.996135 | No warning |

**Meaning:** The group sizes are consistent with the expected equal allocation. This check alone does not guarantee a valid experiment.

Implementation: `srm_test()` in [ab_testing.py](src/ab_testing.py).

</details>

<details>
<summary><b>3. Experiment planning — required sample size</b></summary>

To illustrate how I would plan a future A/B test, I assume:

| Planning input | Value |
| --- | ---: |
| Baseline purchase rate ($p_0$) | 1.0% |
| Minimum detectable effect (MDE) | 0.3 percentage points |
| Target purchase rate ($p_1$) | 1.3% |
| Significance level ($\alpha$) | 5% |
| Statistical power ($1-\beta$) | 80% |
| Allocation | 1:1 |

The effect size is Cohen's $h$ for two proportions:

```math
h=\left|2\arcsin\sqrt{p_1}-2\arcsin\sqrt{p_0}\right|
```

For two equally sized independent groups of $n$ customers each, the normal-approximation power calculation uses the noncentral shift

```math
\lambda=h\sqrt{\frac{n}{2}},
\qquad c=\Phi^{-1}(1-\alpha/2)
```

The two-sided test's power is

```math
\mathrm{Power}(n)=
1-\Phi(c-\lambda)+\Phi(-c-\lambda)
```

where $\Phi$ is the standard normal cumulative distribution function.

I use Statsmodels' `NormalIndPower.solve_power()` to solve for the target power, then round the required sample size up to a whole customer count.

**Result:** 19,744 customers per group, or 39,488 in total. Both observed A/B groups exceed that example sample size.

**Meaning:** This illustrates how to plan a future campaign experiment. These are planning assumptions, not the original experiment's design or a calculation of its actual power.

Implementation: `plan_sample_size()` in [ab_testing.py](src/ab_testing.py). See [Statsmodels effect size](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportion_effectsize.html) and [power calculation](https://www.statsmodels.org/stable/generated/statsmodels.stats.power.NormalIndPower.power.html).

</details>

<details>
<summary><b>4. Purchase rate, lift and estimated extra buyers</b></summary>

I calculate the purchase rate across all assigned customers, not just people who visited the website.

```math
\hat p_g=\frac{k_g}{n_g},
\qquad
CR_g=100\hat p_g
```

Absolute lift in percentage points:

```math
\Delta_{pp}=100(\hat p_B-\hat p_A)
```

Relative lift as a percentage of the control purchase rate:

```math
\mathrm{Relative\ lift}\ (\%)=
100\frac{\hat p_B-\hat p_A}{\hat p_A}
```

Relative lift is undefined if the control rate is zero; the Python code returns a missing value in that case.

Estimated additional buyers in the treatment group:

```math
\widehat{\mathrm{Extra\ buyers}}=
n_B(\hat p_B-\hat p_A)
```

**Result:** A had 122 buyers out of 21,306 customers (0.573%), and B had 267 buyers out of 21,307 customers (1.253%). The absolute lift was 0.681 percentage points, the relative lift was 118.84%, and the estimated additional buyers numbered about 145 (or 68 per 10,000 customers).

The secondary website visit rate is calculated the same way, using the number of visitors in place of buyers:

```math
\mathrm{Visit\ rate}_g\ (\%)=
100\frac{\mathrm{Visitors}_g}{n_g}
```

**Meaning:** The purchase rate was more than twice that of the control group. Purchase rate is the primary outcome; visits are exploratory.

Implementation: `conversion_analysis()` and `run_analysis()` in [ab_testing.py](src/ab_testing.py).

</details>

<details>
<summary><b>5. Hypothesis testing — two-proportion z-test</b></summary>

I test whether there is a difference between the true purchase probabilities of the two groups.

```math
H_0:p_A=p_B,\qquad H_1:p_A\ne p_B
```

The pooled purchase proportion under the null hypothesis is

```math
\hat p=\frac{k_A+k_B}{n_A+n_B}
```

The test statistic is

```math
z=\frac{\hat p_B-\hat p_A}
{\sqrt{\hat p(1-\hat p)
\left(\frac{1}{n_A}+\frac{1}{n_B}\right)}}
```

The two-sided p-value is

```math
p_{\mathrm{value}}=2\left[1-\Phi(|z|)\right]
```

The code uses the z-test when all four expected counts (buyers and non-buyers in both groups) are at least 5. Otherwise, it uses Fisher's exact test.

**Result:** The smallest expected count is 194.50, so the z-test is used. The z-statistic is approximately 7.385, and the p-value is $1.52322\times10^{-13}$. At a 5% significance level, I reject the null hypothesis.

**Meaning:** If both groups had the same real purchase rate, a difference at least this extreme would be very unusual under the test's assumptions. The p-value is not the probability that the null hypothesis is true.

Implementation: `conversion_analysis()` in [ab_testing.py](src/ab_testing.py).

</details>

<details>
<summary><b>6. Confidence interval — Newcombe method for the purchase-rate difference</b></summary>

A p-value alone does not tell us how large the improvement might be. I use the Newcombe method to calculate a 95% confidence interval for the difference between two independent proportions.

First, the Wilson score bounds for group $g$ are

```math
L_g,U_g=
\frac{\hat p_g+\frac{c^2}{2n_g}
\ \mp\ c\sqrt{\frac{\hat p_g(1-\hat p_g)}{n_g}+
\frac{c^2}{4n_g^2}}}
{1+\frac{c^2}{n_g}},
\qquad c=\Phi^{-1}(0.975)
```

Then, with $\widehat{\Delta p}=\hat p_B-\hat p_A$, the Newcombe interval has lower and upper bounds

```math
L_{\Delta}=\widehat{\Delta p}
-\sqrt{(\hat p_B-L_B)^2+(U_A-\hat p_A)^2}
```

```math
U_{\Delta}=\widehat{\Delta p}
+\sqrt{(U_B-\hat p_B)^2+( \hat p_A-L_A)^2}
```

Multiplying the bounds by 100 expresses the interval in percentage points.

**Result:** The estimated lift is +0.681 percentage points, with a 95% confidence interval from +0.501 to +0.864 percentage points. This corresponds to approximately 50 to 86 additional buyers per 10,000 customers.

**Meaning:** The entire interval is positive, which supports an increase in purchases. A confidence interval expresses estimation uncertainty; it does not guarantee the effect of a future campaign.

Implementation: `conversion_analysis()` in [ab_testing.py](src/ab_testing.py), using [Statsmodels' Newcombe method](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.confint_proportions_2indep.html).

</details>

<details>
<summary><b>7. Revenue impact — average revenue and estimated incremental revenue</b></summary>

I calculate average revenue per assigned customer, including those who spent nothing. Let $r_{g,i}$ be the amount spent by customer $i$ in group $g$.

```math
RPC_g=\frac{1}{n_g}\sum_{i=1}^{n_g}r_{g,i}
```

Change in revenue per customer:

```math
\widehat{\Delta RPC}=RPC_B-RPC_A
```

Estimated additional revenue for the customers assigned to the menswear email group:

```math
\widehat{IR}=n_B\,\widehat{\Delta RPC}
```

**Result:** Average revenue per customer was approximately USD 0.65 in A and USD 1.42 in B. Using the unrounded difference of about USD 0.770 and 21,307 treatment customers, the estimated additional revenue is USD 16,402.71.

**Meaning:** This is the estimated revenue gained compared with what group B would have generated without the email, not a directly observed amount of extra revenue. It is not profit or ROI.

Implementation: `revenue_analysis()` in [ab_testing.py](src/ab_testing.py).

</details>

<details>
<summary><b>8. Revenue uncertainty — bootstrap confidence interval</b></summary>

Customer spending is uneven, and most customers spent nothing. I use a nonparametric bootstrap to estimate uncertainty in the difference in mean revenue.

For each of 10,000 bootstrap replications, I sample customers with replacement separately within A and B, keeping each original group size. I then calculate the difference between the resampled group means:

```math
d_b^*=\bar r_B^{*(b)}-\bar r_A^{*(b)},
\qquad b=1,\ldots,10000
```

The 95% percentile bootstrap confidence interval uses the 2.5th and 97.5th percentiles of these differences.

```math
CI_{95\%}=
\left[Q_{0.025}(d^*),Q_{0.975}(d^*)\right]
```

For the estimated total additional revenue in B, I multiply both bounds by $n_B$.

```math
CI_{95\%}(\widehat{IR})=
n_B\left[Q_{0.025}(d^*),Q_{0.975}(d^*)\right]
```

The random seed is set to 42 to make the bootstrap reproducible.

**Result:** The 95% interval for additional revenue per customer is approximately USD 0.48 to USD 1.07. Scaled to the treatment group, the interval is approximately USD 10,321 to USD 22,698.

**Meaning:** Revenue also looks promising, but is a secondary exploratory outcome. Campaign costs and product margins are still needed before deciding to scale.

Implementation: `revenue_analysis()` in [ab_testing.py](src/ab_testing.py).

</details>

### From statistical evidence to a business decision

The recommendation combines the allocation check, the purchase-rate test, the confidence interval, the example minimum detectable effect and the revenue estimate. The positive purchase result meets the example 0.3 percentage-point benchmark, and average revenue per customer is higher in the email group.

That supports considering continued use of the campaign, subject to commercial checks. The statistical analysis alone cannot tell us whether the campaign is profitable.

For the full calculations, see [ab_testing.ipynb](notebooks/ab_testing.ipynb). The reusable implementation is in [ab_testing.py](src/ab_testing.py).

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
