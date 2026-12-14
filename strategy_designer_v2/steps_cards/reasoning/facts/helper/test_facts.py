"""Tests of the facts step (../card.md): the episodes and the summaries on a small series, by hand. No records read."""
import sys
from pathlib import Path

import pandas as pd
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts  # noqa: E402

D = pd.Timestamp("2020-01-01")


def series(vals):
    return pd.Series(vals, index=[D + pd.Timedelta(days=i) for i in range(len(vals))])


def test_an_episode_runs_from_the_last_high_to_the_recovery():
    # day 0 up (a high), days 1-3 down (the low on day 3), day 4 up but not recovered, day 5 recovers
    s = series([0.01, -0.02, -0.01, -0.01, 0.01, 0.05, -0.01])
    per_day, ep = facts.episodes(s)
    assert list(ep.index) == [D, D + pd.Timedelta(days=5)]
    e = ep.loc[D]
    assert e.low == D + pd.Timedelta(days=3) and e.length == 3 and e.days == 4 and e.losing_days == 3
    assert e.points_to_the_low == pytest.approx(-4.0)
    eq = (1 + s).cumprod()
    assert e.depth == pytest.approx(1 - eq.iloc[3] / eq.iloc[0])
    assert per_day.place.iloc[1] == "early third" and per_day.place.iloc[2] == "middle third"
    assert per_day.place.iloc[3] == "late third" and per_day.place.iloc[4] == "after the low"
    assert per_day.place.iloc[0] is None and per_day.place.iloc[5] is None      # highs belong to no episode


def test_a_first_day_loss_starts_an_episode_from_the_day_before():
    per_day, ep = facts.episodes(series([-0.01, -0.01, 0.03]))
    assert list(ep.index) == [D - pd.Timedelta(days=1)] and ep.iloc[0].losing_days == 2


def test_the_summaries_add_up():
    s = series([0.01, -0.02, -0.01, 0.04])
    per_day, ep = facts.episodes(s)
    rows = []
    for d, v in s.items():                      # two strategies on one coin; their parts add up to the day
        rows.append({"day": d, "coin": "BTC", "strategy": "r__001-01_a_1d", "value": v * 0.75, "regime": "rising calm",
                     "box": "rising calm, long", "fall": "outside"})
        rows.append({"day": d, "coin": "BTC", "strategy": "r__002-01_b_1d", "value": v * 0.25, "regime": "unknown",
                     "box": "unknown, flat", "fall": "outside"})
    obs = pd.DataFrame(rows)
    mkt = pd.DataFrame({"coins": 1, "market_return": s, "share_falling": (s < 0).astype(float), "spread": 0.0,
                        "move_vs_usual": 1.0})
    f = facts.facts(obs, per_day, ep, mkt, pd.Series("rising calm", index=s.index), {"001-01": ["trend"]})
    assert f["coverage"]["losing_days"] == 2 and f["coverage"]["days"] == 4
    who = {r["short"]: r for r in f["who"]}
    assert who["001-01"]["points_losing_days"] == pytest.approx(-2.25) and who["001-01"]["kind"] == "trend"
    assert who["002-01"]["points_losing_days"] == pytest.approx(-0.75) and who["002-01"]["kind"] == "none named"
    assert sum(r["share_of_the_losing_days_loss"] for r in f["who"]) == pytest.approx(1.0)
    assert sum(r["points_losing_days"] for r in f["when_within_an_episode"]) == pytest.approx(-3.0)
    assert f["what_the_market_did"]["losing days"]["share_falling"] == 1.0
