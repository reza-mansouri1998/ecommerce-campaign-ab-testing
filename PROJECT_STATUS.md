# Project status

Last updated: 2027-01-01

**Current phase:** Phase 3 completed.

## Progress

- [x] Phase 0: Project setup and experiment planning.
- [x] Phase 1: Data ingestion, cleaning and validation.
- [x] Phase 2: Exploratory data analysis.
- [x] Phase 3: Statistical A/B testing and business results.
- [ ] Phase 4: Streamlit dashboard.
- [ ] Phase 5: Unit tests and GitHub Actions.
- [ ] Phase 6: Final review and documentation.

## Completed in Phase 3

- Completed the A/B testing notebook with four graphs and simple explanations.
- Created reusable statistical functions in `src/ab_testing.py`.
- Ran the script and confirmed that its results match the notebook.
- Generated `data/processed/ab_test_results.json` for the dashboard.
- Summarized the findings in `reports/results.md`.

## Verified results

- 64,000 original customer records; 42,613 used in the A/B test.
- All 26 dbt data quality tests passed.
- No missing values in the analyzed fields or unexpected group-size differences.
- Conversion increased from 0.57% to 1.25%.
- Estimated additional revenue: $16,402.71, before costs.

## Next steps

- Build the Streamlit dashboard using the generated JSON results.
- Confirm dependency version pinning before final testing.

The notebook remains a standalone explanation of the experiment. The script provides the reusable analysis for the dashboard. Both were checked against the same results.
