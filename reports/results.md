# A/B test results

## What we tested

Does a menswear promotional email lead to more purchases than no email?

We analyzed 42,613 customers from the Hillstrom experiment over two weeks. Group A was assigned no email, and group B was assigned the menswear email. The womenswear group was excluded from this comparison by design.

## Main results

| Metric | A — No email | B — Menswear email |
| --- | ---: | ---: |
| Customers | 21,306 | 21,307 |
| Buyers | 122 | 267 |
| Conversion rate | 0.57% | 1.25% |
| Website visit rate | 10.62% | 18.28% |
| Revenue per customer | $0.65 | $1.42 |

## Can we trust the difference?

- The data quality and group balance checks passed. There was no warning about unexpected group sizes (SRM).
- The conversion test gave a p-value of 1.52e-13, well below 0.05. This is strong evidence that the campaign improved conversion.
- For future planning, we estimated that 19,744 customers per group would be needed to detect a 0.3 percentage point increase from a 1% baseline with 80% power. Both groups exceeded that sample size.

## What does this mean for the business?

- Conversion increased by 0.681 percentage points, or 118.84% relative to group A.
- The estimated improvement is 68 extra buyers per 10,000 customers (95% confidence interval: 50 to 86).
- Revenue increased by an estimated $0.77 per customer (95% bootstrap interval: $0.48 to $1.07).
- For group B, that means about $16,403 in estimated additional revenue (95% interval: $10,321 to $22,698).

## Recommendation

Consider continuing the campaign. The purchase rate improved, and the revenue results are encouraging. However, revenue and visits are secondary, exploratory measures. Check campaign costs and profit margins before scaling. We cannot calculate profit or ROI from this dataset, and the results may not apply to other customers or retailers.

See the [notebook](../notebooks/ab_testing.ipynb) for the full analysis and the [experiment plan](experiment_plan.md) for the methods.
