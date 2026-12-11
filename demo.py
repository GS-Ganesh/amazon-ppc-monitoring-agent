"""Run the rules on fictional data and print both reports:  python demo.py

Add --save to refresh docs/sample_report.md. Nothing is posted or changed.
"""
import sys
from datetime import date
from pathlib import Path

import pandas as pd

from src.report import daily_check, negative_keyword_report

ROOT = Path(__file__).parent


def build() -> str:
    def load(name):
        return pd.read_csv(ROOT / "data" / f"sample_{name}.csv")

    daily = daily_check(load("month_days"), load("previous_pull"), load("limits"), full_rows=5,
                        today=date(2030, 1, 16), source="data/sample_month_days.csv (fictional)")
    negatives = negative_keyword_report(load("search_terms"), sales_6m={"Travel Mug"},
                                        targeted={"ceramic mug"}, period="30 days to 2030-01-15")
    return daily + "\n" + negatives


if __name__ == "__main__":
    report = build()
    print(report)
    if "--save" in sys.argv:
        (ROOT / "docs" / "sample_report.md").write_text(report)
