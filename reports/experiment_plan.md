# A/B test analysis plan

## Objective

Find out whether the menswear promotional email increases purchases and revenue. This is a plan for analyzing an existing experiment, prepared before examining campaign outcomes. It is not the original experiment's plan.

## Experiment setup

The [Hillstrom experiment](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html) randomly assigned 64,000 customers who had purchased within the previous 12 months to three groups. Results were tracked for two weeks.

| Group | Customers | Role |
| --- | ---: | --- |
| No email | 21,306 | Control (A) |
| Menswear email | 21,307 | Treatment (B) |
| Womenswear email | 21,387 | Excluded by design |

Keep each customer in their assigned group, including those who did not buy. The CSV has no original customer ID, so use a technical row ID. Do not remove customers just because their attributes match.

## Hypothesis and metrics

- H0: Both groups have the same conversion rate.
- H1: Their conversion rates differ.
- Primary metric: conversion rate (purchasing customers / all assigned customers).
- Secondary metrics: website visit rate, absolute and relative conversion lift, revenue per customer, incremental revenue per customer and estimated incremental revenue for group B.

Include zero spending in average revenue. Revenue is in dollars. Check for a decline in revenue as a guardrail. Unsubscribes, spam complaints, campaign cost and margins are unavailable.

## Statistical methods

- Check missing values, valid groups, binary outcomes and spending consistency. Investigate problems and document exclusions.
- Check sample ratio mismatch (SRM) using a chi-square test against equal allocation across all three groups and the 50/50 split in the chosen pair. A p-value below 0.05 flags a possible allocation issue.
- Check pre-campaign customer balance using standardized differences for numeric variables and category shares for categorical variables.
- Use a two-sided two-proportion z-test at 5% significance. Check independence and adequate counts; use Fisher's exact test if counts are too small.
- Report the conversion difference in percentage points, 95% Newcombe confidence interval, p-value and relative lift (undefined if the control rate is zero).
- Bootstrap the revenue difference by resampling customers separately within each group (10,000 resamples, seed 42, 95% percentile interval). Multiply the difference by the treatment headcount to estimate incremental revenue.
- Treat secondary metrics and segment comparisons as exploratory.

## Power and duration

For future planning, assume a 1% baseline conversion rate and a minimum detectable effect (MDE) of 0.3 percentage points: 30 extra purchases per 10,000 customers. These are assumptions, not historical results.

Calculate the required sample size for 80% power, 5% significance and a two-sided test. Compare it with the available sample. Do not calculate power using the observed effect.

Analyze the fixed two-week window once. For future experiments, agree on the sample size and end date before starting. Do not stop early just because a p-value becomes significant.

## Business decision

Consider continuing if the conversion improvement is statistically reliable and commercially meaningful, with no credible evidence of revenue harm. Use the hypothetical MDE as a reference, not a proven business threshold.

Reject the campaign if evidence indicates harm or rules out a useful improvement. Collect more evidence if uncertainty remains. A non-significant result is not proof of no effect.

Without costs and margins, actual profit and ROI cannot be calculated. Discuss data quality, randomization, missing information and the limits of generalizing to other customers or countries.
