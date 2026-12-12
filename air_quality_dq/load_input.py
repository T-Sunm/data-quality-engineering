import duckdb
from pathlib import Path

csv_path = Path(
    "../data/processed/air_quality_remediated.csv"
).resolve()

if not csv_path.is_file():
    raise FileNotFoundError(csv_path)

with duckdb.connect("air_quality_41.duckdb") as con:
    con.execute("CREATE SCHEMA IF NOT EXISTS input")

    con.execute("""
        CREATE OR REPLACE TABLE input.air_quality_remediated AS
        SELECT *
        FROM read_csv(
            ?,
            header = true,
            all_varchar = true
        )
    """, [str(csv_path)])

    count = con.execute(
        "SELECT COUNT(*) FROM input.air_quality_remediated"
    ).fetchone()[0]

    print("Loaded records:", count)
