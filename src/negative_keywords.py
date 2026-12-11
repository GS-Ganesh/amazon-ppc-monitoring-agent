import pandas as pd


def negative_keyword_candidates(terms_30d: pd.DataFrame, sales_6m: set, targeted: set,
                                min_spend: float = 3.0, limit: int = 10) -> pd.DataFrame:
    """Shortlist search terms to negate.

    terms_30d columns: search_term, spend, sales (last 30 days).
    sales_6m: terms that had any sales in the last 6 months.
    targeted: keywords targeted in any active campaign.
    """
    c = terms_30d[(terms_30d["spend"] >= min_spend) & (terms_30d["sales"] == 0)]
    c = c[~c["search_term"].isin(sales_6m) & ~c["search_term"].isin(targeted)]
    return c.sort_values("spend", ascending=False).head(limit).reset_index(drop=True)
