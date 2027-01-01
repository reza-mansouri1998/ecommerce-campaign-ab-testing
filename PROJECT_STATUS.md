# Project status

Last updated: 2027-01-01

**Current phase:** Phase 2 completed.

**Completed phases:**
- Phase 0: Project initialization and planning.
- Phase 1: Data ingestion, cleaning and transformation.
- Phase 2: Exploratory data analysis.

**Current tasks:** Prepare for statistical A/B testing.

**Files created or modified:**
- notebooks/eda.ipynb
- requirements.txt

**Important technical decisions:**
- Examine pre-campaign characteristics only during EDA.
- Use standardized mean differences to check group balance.

**Verified results:**
- 64,000 original customer records.
- 42,613 A/B testing customers.
- All 26 dbt tests passed.
- No missing values in the EDA variables or repeated row IDs.
- Largest absolute SMD: 0.016.

**Outstanding issues:** Confirm dependency version pinning.

**Next action:** Phase 3 - Statistical A/B testing.

