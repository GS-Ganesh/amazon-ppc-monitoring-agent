import calendar
from datetime import date


def pacing(spent: float, limit: float, today: date) -> dict:
    """Spend vs limit vs share of month elapsed.

    A missing or zero limit returns None for the limit-based figures, so it is
    never mistaken for 0% used. Days left never goes below zero.
    """
    days = calendar.monthrange(today.year, today.month)[1]
    has_limit = bool(limit and limit > 0)
    daily = spent / today.day
    days_left = max(limit - spent, 0) / daily if has_limit and daily > 0 else None
    return {"spent": round(spent, 2), "limit": limit if has_limit else None,
            "over_by": round(max(spent - limit, 0), 2) if has_limit else None,
            "pct_used": round(spent / limit * 100, 1) if has_limit else None,
            "pct_month": round(today.day / days * 100, 1),
            "days_of_budget_left": None if days_left is None else round(days_left, 1)}
