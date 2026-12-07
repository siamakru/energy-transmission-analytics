import duckdb
from pathlib import Path

from energy_analytics.config import DB_PATH


def get_connection(path: str | Path = DB_PATH) -> duckdb.DuckDBPyConnection:
    database_path = str(path)
    if not database_path.startswith("md:"):
        Path(database_path).parent.mkdir(parents=True, exist_ok=True)

    con = duckdb.connect(database_path)
    con.execute("CREATE SCHEMA IF NOT EXISTS raw")
    return con