#!/usr/bin/env python3
"""Generate a 100k-row, 50-column CSV of random data for the DuckDB sandbox.

Columns cycle through 5 types (int, float, category, date, bool) so the
output exercises a mix of DuckDB column types when loaded.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

ROWS = 100_000
COLS = 50
OUT = Path(__file__).parent / "sample.csv"

CATEGORIES = ["alpha", "beta", "gamma", "delta", "epsilon"]
EPOCH = date(2020, 1, 1)


def gen_value(col_idx: int) -> object:
    kind = col_idx % 5
    if kind == 0:
        return random.randint(0, 1_000_000)
    if kind == 1:
        return round(random.uniform(-1000, 1000), 4)
    if kind == 2:
        return random.choice(CATEGORIES)
    if kind == 3:
        return (EPOCH + timedelta(days=random.randint(0, 2000))).isoformat()
    return random.choice([True, False])


def main() -> None:
    random.seed(42)
    headers = [f"col_{i:02d}" for i in range(COLS)]
    with OUT.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        for _ in range(ROWS):
            writer.writerow([gen_value(i) for i in range(COLS)])
    print(f"Wrote {ROWS:,} rows x {COLS} cols -> {OUT}")


if __name__ == "__main__":
    main()
