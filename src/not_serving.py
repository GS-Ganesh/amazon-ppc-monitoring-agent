import pandas as pd

COLUMNS = ["brand", "campaign", "first_dark_day", "last_daily_spend"]


def not_serving(df: pd.DataFrame, settled_dates: list) -> pd.DataFrame:
    """Campaigns that served on a settled day and are dark in their latest row.

    df columns: date, brand, campaign, impressions, spend.
    A campaign that went dark and recovered is not reported. Missing rows mean
    reporting lag, so only a real row with 0 impressions counts as dark.
    Campaigns are matched by brand and name, because names repeat across brands.
    """
    rows = []
    for (brand, campaign), g in df.sort_values("date").groupby(["brand", "campaign"]):
        serving = g[g["impressions"] > 0]
        if serving.empty or g["impressions"].iloc[-1] > 0:
            continue
        last_served = serving["date"].iloc[-1]
        if not serving["date"].isin(settled_dates).any():
            continue
        rows.append({"brand": brand, "campaign": campaign,
                     "first_dark_day": g[g["date"] > last_served]["date"].iloc[0],
                     "last_daily_spend": float(serving["spend"].iloc[-1])})
    return pd.DataFrame(rows, columns=COLUMNS)
