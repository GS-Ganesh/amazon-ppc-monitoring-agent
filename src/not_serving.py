import pandas as pd


def not_serving(df: pd.DataFrame, settled_dates: list) -> pd.DataFrame:
    """Campaigns that served on settled days and now show a row with 0 impressions.

    df columns: date, brand, campaign, impressions, spend.
    Returns campaign, first dark day, last daily spend.
    """
    served = set(df[df["date"].isin(settled_dates) & (df["impressions"] > 0)]["campaign"])
    rows = []
    for camp, g in df[df["campaign"].isin(served)].sort_values("date").groupby("campaign"):
        dark = g[g["impressions"] == 0]
        if dark.empty:
            continue
        first_dark = dark["date"].min()
        before = g[(g["date"] < first_dark) & (g["spend"] > 0)]
        rows.append({"campaign": camp, "brand": g["brand"].iloc[0], "first_dark_day": first_dark,
                     "last_daily_spend": float(before["spend"].iloc[-1]) if not before.empty else 0.0})
    return pd.DataFrame(rows)
