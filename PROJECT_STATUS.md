
# Project status

Last updated: 2027-01-01

**Current phase:** Phase 1 completed.

**Completed phases:**
- Phase 0: Project initialization and experiment planning.
- Phase 1: Data ingestion, cleaning and transformation.

**Current tasks:** Prepare for exploratory data analysis.

**Files created or modified:**
- src/ingest.py
- dbt configuration files
- dbt staging and mart models
- dbt data quality tests
- .gitignore

**Important technical decisions:**
- Preserve all original customer records.
- Use DuckDB and dbt for data preparation.
- Use only the control and menswear groups for A/B testing.
- Use a technical row ID instead of an original customer ID.

**Verified results:**
- 64,000 customer records loaded.
- 42,613 customers prepared for A/B testing.
- All 26 data quality tests passed.
- No errors or warnings.

**Outstanding issues:** Confirm dependency version pinning.

**Next action:** Phase 2 - Exploratory data analysis.
