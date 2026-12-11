import pandas as pd


def _clean(term) -> str:
    """Compare terms ignoring case and extra spaces."""
    return " ".join(str(term).lower().split())


def negative_keyword_candidates(terms_30d: pd.DataFrame, sales_6m: set, targeted: set,
                                min_spend: float = 3.0, limit: int = 10) -> pd.DataFrame:
    """Shortlist search terms to negate.

    terms_30d columns: search_term, spend, sales (last 30 days).
    sales_6m: terms that had any sales in the last 6 months.
    targeted: keywords targeted in any active campaign.
    A term that appears in several campaigns is added up first, so a sale in one
    campaign protects it everywhere.
    """
    totals = (terms_30d.assign(search_term=terms_30d["search_term"].map(_clean))
              .groupby("search_term", as_index=False)[["spend", "sales"]].sum())
    protected = {_clean(t) for t in set(sales_6m) | set(targeted)}
    c = totals[(totals["spend"] >= min_spend) & (totals["sales"] == 0)
               & ~totals["search_term"].isin(protected)]
    return c.sort_values("spend", ascending=False).head(limit).reset_index(drop=True)
