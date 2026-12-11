from datetime import date
import pandas as pd
from src.pacing import pacing
from src.not_serving import not_serving
from src.negative_keywords import negative_keyword_candidates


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
