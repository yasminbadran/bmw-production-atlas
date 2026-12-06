"""Rebuild the portable SQLite data from the source CSVs."""
from pathlib import Path
import csv
import sqlite3

BASE = Path(__file__).resolve().parent
DB = BASE / "data" / "bmw.sqlite3"


def seed(db_path=DB):
    with sqlite3.connect(db_path) as db:
        db.executescript((BASE / "schema.sql").read_text(encoding="utf-8"))
        # Insert in dependency order. Re-running uses the same primary keys.
        for table, columns in (
            ("plants", ("id", "plant", "country")),
            ("production", ("plant_id", "year", "units")),
            ("models", ("plant_id", "year", "model")),
            ("vehicle_sales", ("series", "year", "units")),
            ("vehicle_performance", ("trim", "seconds", "source")),
            ("market_volumes", ("market", "name", "year", "units")),
            ("market_passenger_totals", ("market", "year", "units")),
            ("market_brands", ("market", "year", "brand", "units")),
        ):
            with (BASE / "data" / f"{table}.csv").open(newline="", encoding="utf-8") as f:
                rows = [tuple(row[k] for k in columns) for row in csv.DictReader(f)]
            names, marks = ", ".join(columns), ", ".join("?" for _ in columns)
            db.executemany(f"INSERT OR REPLACE INTO {table} ({names}) VALUES ({marks})", rows)


if __name__ == "__main__":
    seed()
