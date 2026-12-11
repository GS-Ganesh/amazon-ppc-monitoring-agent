from __future__ import annotations

import pandas as pd


def settled_days(df: pd.DataFrame, full_rows: int, prev_spend: dict | None = None) -> pd.DataFrame:
    """Return per-day status.

    df columns: date, campaign, spend. One row per campaign per day.
    A day is settled if rows are within 2% of full_rows and spend moved
    less than 1% since the previous pull (prev_spend: date -> spend).
    """
    prev_spend = prev_spend or {}
    out = []
    for date, g in df.groupby("date"):
        rows = len(g)
        spend = float(g["spend"].sum())
        rows_ok = abs(rows - full_rows) <= full_rows * 0.02
        prev = prev_spend.get(date)
        spend_ok = prev is not None and ((prev == 0 and spend == 0) or (prev > 0 and abs(spend - prev) / prev < 0.01))
        out.append({"date": date, "rows": rows, "spend": spend,
                    "settled": rows_ok and spend_ok,
                    "failed_test": None if rows_ok and spend_ok else ("row_count" if not rows_ok else "spend_moving")})
    return pd.DataFrame(out, columns=["date", "rows", "spend", "settled", "failed_test"])
