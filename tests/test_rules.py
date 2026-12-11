from datetime import date
from pathlib import Path

import pandas as pd

from demo import build
from src.negative_keywords import negative_keyword_candidates
from src.not_serving import not_serving
from src.pacing import pacing
from src.settled_days import settled_days


def test_pacing_over_limit():
    r = pacing(1380, 1000, date(2026, 1, 16))
    assert r["over_by"] == 380


def test_not_serving_finds_dark_campaign():
    df = pd.read_csv("data/sample_campaign_days.csv")
    r = not_serving(df, ["2026-01-10", "2026-01-11"])
    assert list(r["campaign"]) == ["Camp 1"]
    assert r.iloc[0]["first_dark_day"] == "2026-01-12"


def test_negative_keywords_filters():
    t = pd.DataFrame({"search_term": ["a", "b", "c"], "spend": [5, 5, 1], "sales": [0, 0, 0]})
    r = negative_keyword_candidates(t, sales_6m={"b"}, targeted=set())
    assert list(r["search_term"]) == ["a"]


def _days(*rows):
    return pd.DataFrame(rows, columns=["date", "brand", "campaign", "impressions", "spend"])


def test_recovered_campaign_is_not_reported():
    df = _days(("2030-01-01", "A", "C", 10, 5.0), ("2030-01-02", "A", "C", 0, 0.0), ("2030-01-03", "A", "C", 10, 5.0))
    assert not_serving(df, ["2030-01-01"]).empty


def test_same_campaign_name_in_two_brands_stays_separate():
    df = _days(("2030-01-01", "A", "C", 10, 5.0), ("2030-01-02", "A", "C", 0, 0.0),
               ("2030-01-01", "B", "C", 10, 9.0), ("2030-01-02", "B", "C", 10, 9.0))
    r = not_serving(df, ["2030-01-01"])
    assert r.to_dict("records") == [{"brand": "A", "campaign": "C", "first_dark_day": "2030-01-02", "last_daily_spend": 5.0}]


def test_missing_row_is_lag_not_a_dark_campaign():
    df = _days(("2030-01-01", "A", "C", 10, 5.0), ("2030-01-02", "A", "D", 10, 5.0))
    assert not_serving(df, ["2030-01-01"])["campaign"].empty


def test_pacing_never_shows_negative_days_left():
    assert pacing(1380, 1000, date(2030, 1, 16))["days_of_budget_left"] == 0


def test_pacing_without_a_limit_is_unknown_not_zero():
    r = pacing(50, 0, date(2030, 1, 16))
    assert r["pct_used"] is None and r["days_of_budget_left"] is None


def test_past_sale_protects_a_term_whatever_the_capitals():
    t = pd.DataFrame({"search_term": ["Red  Mug"], "spend": [5], "sales": [0]})
    assert negative_keyword_candidates(t, {"red mug"}, set()).empty


def test_term_is_added_up_across_campaigns():
    t = pd.DataFrame({"search_term": ["x", "X", "y", "y"], "spend": [2, 2, 5, 5], "sales": [0, 0, 0, 9]})
    assert list(negative_keyword_candidates(t, set(), set())["search_term"]) == ["x"]


def test_settled_day_needs_full_rows_and_stable_spend():
    df = _days(("d1", "A", "C", 1, 10.0), ("d1", "A", "D", 1, 10.0), ("d2", "A", "C", 1, 10.0),
               ("d3", "A", "C", 1, 10.0), ("d3", "A", "D", 1, 10.0))
    r = settled_days(df, full_rows=2, prev_spend={"d1": 20.0, "d2": 10.0, "d3": 15.0})
    assert list(r["settled"]) == [True, False, False]
    assert list(r["failed_test"])[1:] == ["row_count", "spend_moving"]


def test_duplicated_rows_are_not_a_settled_day():
    df = _days(("d1", "A", "C", 1, 10.0), ("d1", "A", "C", 1, 10.0))
    assert not settled_days(df, full_rows=1, prev_spend={"d1": 20.0})["settled"].iloc[0]


def test_saved_sample_report_matches_the_code():
    assert build() == Path("docs/sample_report.md").read_text()
