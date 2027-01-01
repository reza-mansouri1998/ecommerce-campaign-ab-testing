from hashlib import sha256
from pathlib import Path

import duckdb
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "raw" / "hillstrom.csv"
DB_PATH = ROOT / "data" / "processed" / "analytics.duckdb"

EXPECTED_SHA256 = "0e5893329d8b93cefecc571777672028290ab69865718020c78c7284f291aece"

EXPECTED_COLUMNS = [
    "recency", "history_segment", "history", "mens", "womens",
    "zip_code", "newbie", "channel", "segment", "visit",
    "conversion", "spend",
]


def ingest_data():
    # Verify the original file before loading.
    if sha256(CSV_PATH.read_bytes()).hexdigest() != EXPECTED_SHA256:
        raise ValueError("The CSV checksum does not match the verified dataset.")

    # Keep source values as text. Cleaning and type conversion happen in dbt.
    data = pd.read_csv(CSV_PATH, dtype=str, keep_default_na=False)

    if data.columns.tolist() != EXPECTED_COLUMNS:
        raise ValueError("Unexpected CSV columns.")

    if len(data) != 64_000:
        raise ValueError("Unexpected number of customer records.")

    # Technical row ID, based on the verified file's original row order.
    data.insert(0, "row_id", range(1, len(data) + 1))

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with duckdb.connect(str(DB_PATH)) as conn:
        conn.execute("CREATE SCHEMA IF NOT EXISTS raw")
        conn.register("source_data", data)
        conn.execute("""
            CREATE OR REPLACE TABLE raw.hillstrom AS
            SELECT * FROM source_data
        """)

        total = conn.execute(
            "SELECT COUNT(*) FROM raw.hillstrom"
        ).fetchone()[0]

        groups = conn.execute("""
            SELECT segment, COUNT(*) AS customers
            FROM raw.hillstrom
            GROUP BY segment
            ORDER BY segment
        """).fetchall()

    print(f"Database: {DB_PATH}")
    print(f"Customer records loaded: {total:,}")
    for group, count in groups:
        print(f"{group}: {count:,}")


if __name__ == "__main__":
    ingest_data()
