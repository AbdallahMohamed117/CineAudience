import duckdb
from pathlib import Path

from_path = Path("../data/raw/ml-32m/")
to_path = Path("../data/raw/parquet/ml-32m/")
to_path.mkdir(parents=True, exist_ok=True)  

for file in from_path.glob("*.csv"):
    out = to_path / f"{file.stem}.parquet"
    duckdb.sql(f"""
        COPY (SELECT * FROM read_csv('{file.as_posix()}'))
        TO '{out.as_posix()}'
        (FORMAT parquet, COMPRESSION zstd, ROW_GROUP_SIZE 100_000)
    """)
    print(f"{file.name} -> {out.name}")
