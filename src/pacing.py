import calendar
from datetime import date


def pacing(spent: float, limit: float, today: date) -> dict:
    """Spend vs limit vs share of month elapsed."""
    days = calendar.monthrange(today.year, today.month)[1]
    pct_month = today.day / days * 100
    pct_used = spent / limit * 100 if limit else 0.0
    daily = spent / today.day if today.day else 0.0
    days_left = (limit - spent) / daily if daily > 0 else None
    return {"spent": round(spent, 2), "limit": limit, "over_by": round(max(spent - limit, 0), 2),
            "pct_used": round(pct_used, 1), "pct_month": round(pct_month, 1),
            "days_of_budget_left": None if days_left is None else round(days_left, 1)}
