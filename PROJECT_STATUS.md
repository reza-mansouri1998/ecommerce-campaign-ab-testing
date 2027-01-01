# Project status

Last updated: 2027-01-01

**Current phase:** Phase 4 completed.

## Progress

- [x] Phase 0: Project setup and experiment planning.
- [x] Phase 1: Data ingestion, cleaning and validation.
- [x] Phase 2: Exploratory data analysis.
- [x] Phase 3: Statistical A/B testing and business results.
- [x] Phase 4: Streamlit dashboard.
- [ ] Phase 5: Unit tests and GitHub Actions.
- [ ] Phase 6: Final review and documentation.

## Completed in Phase 4

- Built a Streamlit dashboard with four pages: Overview, Conversion, Revenue and Evaluation.
- Added clear graphs and short explanations of the results.
- Added a custom theme to match my other project.
- Checked all four pages locally and saved 12 screenshots in `assets/`.

The dashboard reads the saved experiment results. It does not run a live A/B test.

## Key results

- 42,613 customers included in the A/B test.
- All 26 dbt data quality tests passed.
- Purchase rate increased from 0.57% to 1.25%.
- Estimated extra revenue: $16,402.71 before costs.

## Next steps

- Confirm dependency versions.
- Write unit tests for the A/B testing functions.
- Set up GitHub Actions to run the tests automatically.
