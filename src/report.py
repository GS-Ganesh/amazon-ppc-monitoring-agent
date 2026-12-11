"""Turn rule results into the markdown drafts described in templates/."""
from datetime import date

import pandas as pd

from src.negative_keywords import negative_keyword_candidates
from src.not_serving import not_serving
from src.pacing import pacing
from src.settled_days import settled_days


def _table(headers: list, rows: list) -> str:
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(lines if rows else lines + ["| None |" + " |" * (len(headers) - 1)])


def daily_check(days: pd.DataFrame, previous: pd.DataFrame, limits: pd.DataFrame,
                full_rows: int, today: date, source: str) -> str:
    status = settled_days(days, full_rows, dict(zip(previous["date"], previous["spend"])))
    dark = not_serving(days, list(status[status["settled"]]["date"]))
    budget, flags = [], []
    for brand, spent in days.groupby("brand")["spend"].sum().items():
        options = limits[limits["brand"] == brand]
        conflict = options["limit"].nunique() > 1
        approved = (options["approved"] == "yes").all() and not options.empty
        if conflict:
            listed = ", ".join(f"${r.limit:,} ({r.source})" for r in options.itertuples())
            flags.append(f"CONFLICT: {brand} has different limits: {listed}. A decision maker must choose.")
        elif options.empty:
            flags.append(f"No limit found: {brand}")
        elif not approved:
            flags.append(f"Limit pending approval: {brand}")
        limit = None if conflict or options.empty else float(options["limit"].iloc[0])
        p = pacing(spent, limit, today)
        shown = "CONFLICT" if conflict else "not set" if limit is None else f"${limit:,.0f}"
        if limit is not None and not approved:
            shown += " (pending approval)"
        if p["over_by"]:
            flags.append(f"Over limit: {brand} by ${p['over_by']:,.2f}")
        budget.append([brand, f"${p['spent']:,.2f}", shown,
                       "-" if p["pct_used"] is None else f"{p['pct_used']}%", f"{p['pct_month']}%",
                       "-" if p["days_of_budget_left"] is None else p["days_of_budget_left"]])
    unsettled = status[~status["settled"]]
    return "\n\n".join([
        f"# Daily Check - {today.isoformat()}",
        "## Days left / not serving (top)",
        _table(["Brand", "Campaign not serving", "First dark day", "Last daily spend"],
               [[r.brand, r.campaign, r.first_dark_day, f"${r.last_daily_spend:.2f}"] for r in dark.itertuples()]),
        "## Budget status",
        _table(["Brand", "Spent", "Limit", "% used", "% of month", "Days left"], budget),
        "## Days not settled yet",
        f"{len(status) - len(unsettled)} of {len(status)} days are settled.",
        _table(["Day", "Rows", "Spend", "Test failed"],
               [[r.date, r.rows, f"${r.spend:.2f}", r.failed_test] for r in unsettled.itertuples()]),
        "## Flags",
        "\n".join(f"- {f}" for f in flags) or "- None",
        f"Sources: {source}",
    ]) + "\n"


def negative_keyword_report(terms: pd.DataFrame, sales_6m: set, targeted: set, period: str) -> str:
    shortlist = negative_keyword_candidates(terms, sales_6m, targeted)
    return "\n\n".join([
        f"# Negative Keyword Report - {period}",
        _table(["Search term", "30-day spend", "30-day sales"],
               [[r.search_term, f"${r.spend:.2f}", f"${r.sales:.2f}"] for r in shortlist.itertuples()]),
        f"Suggested this cycle: {len(shortlist)} terms. A person reviews before applying.",
    ]) + "\n"
