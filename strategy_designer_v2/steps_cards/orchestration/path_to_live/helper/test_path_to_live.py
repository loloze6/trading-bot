"""The rules of common/path_to_live.md on hand-made figures: what the live bot could trade, better or keep live, the final test's three answers, the order of the tests."""
import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import path_to_live as P  # noqa: E402
import tradable as T  # noqa: E402

DAY = pd.date_range("2018-01-01", "2026-08-31")


def futures(folder, coin, days):
    (folder / f"krakenfutures_{coin}_analytics_1d.csv").write_text("timestamp,volume\n" + "".join(f"{d:%Y-%m-%d},1\n" for d in days))


def test_the_youngest_live_coin_sets_the_history_and_a_hole_starts_it_again(tmp_path):
    futures(tmp_path, "AUSD", pd.date_range("2022-03-23", "2026-12-20"))
    futures(tmp_path, "BUSD", [d for d in pd.date_range("2022-03-23", "2026-12-20") if not "2024-05-01" <= f"{d:%Y-%m-%d}" <= "2024-05-03"])
    assert T.first_day("BUSD", tmp_path) == dt.date(2024, 5, 4)
    assert T.history(["AUSD", "BUSD"], dt.date(2026, 5, 4), tmp_path) == (730, "BUSD")


def test_a_strategy_enters_when_its_data_and_its_history_exist_live(tmp_path):
    futures(tmp_path, "AUSD", pd.date_range("2022-01-01", "2026-12-20"))
    need = {"fits": (1000, ()), "exact": (1096, ()), "long": (1097, ()), "count": (10, ("trade_count",))}
    ok, out = T.tradable(list(need), {k: k for k in need}, ["AUSD"], dt.date(2025, 1, 1), tmp_path, needs=need.get)
    assert ok == ["fits", "exact"] and out == {"long": "needs 1097 days of history, AUSD has 1096", "count": "data the bot does not fetch: trade_count"}


def test_the_lead_must_pass_what_luck_explains_which_comes_from_the_two_versions():
    rng = np.random.default_rng(0); live = pd.Series(rng.normal(0, .01, len(DAY)), DAY); noise = pd.Series(rng.normal(0, .01, len(DAY)), DAY); noise -= noise.mean()
    near, far = live + .0002 + noise * .1, live + .0002 + noise
    a, b = P.lead(near, live), P.lead(far, live)
    assert a["luck"] < b["luck"] and a["lead"] == pytest.approx(.0002 * 365, rel=.1)          # the same lead, more alike: less luck
    assert P.choice_answer(a) == "BETTER"
    assert P.lead(near[-400:], live)["luck"] > a["luck"]                                       # fewer days: more luck
    assert P.choice_answer({"lead": .02, "luck": .03, "lead_from_2022": .02}) == "KEEP LIVE"
    assert P.choice_answer({"lead": .09, "luck": .03, "lead_from_2022": -.01}) == "KEEP LIVE"
    assert P.choice_answer(P.lead(live, live)) == "KEEP LIVE"                                  # the same version


def test_the_final_test_s_answers():
    rng = np.random.default_rng(1); replay = pd.Series(rng.normal(.001, .02, len(DAY)), DAY); own = replay * .5
    limit = P.bar(replay, own, 110)
    s = np.expm1(np.log1p(own).rolling(110).sum().dropna())
    assert (s < limit).mean() == pytest.approx(.10, abs=.005)                                  # the replay read at the version's own swing
    assert P.final_answer(59, 1, limit) == "TOO EARLY"
    assert P.final_answer(110, limit, limit) == "CONFIRMED" and P.final_answer(110, limit - 1e-6, limit) == "REJECTED"


def test_a_test_waits_for_the_answer_that_leads_to_it_and_the_final_test_is_taken_once(tmp_path, monkeypatch):
    monkeypatch.setattr(P.up, "PORTFOLIOS", tmp_path); (tmp_path / "v1").mkdir(); f = tmp_path / "v1" / "path_to_live.json"
    say = {"2": "NOT A CANDIDATE", "3": "BETTER", "4": "CONFIRMED"}
    monkeypatch.setattr(P, "candidate", lambda n, w: {"answer": say["2"], "x": np.float64(1.5), "y": np.bool_(True)})
    monkeypatch.setattr(P, "choice", lambda n, w: {"answer": say["3"]}); monkeypatch.setattr(P, "final", lambda n, w: {"answer": say["4"]})
    with pytest.raises(SystemExit, match="after test 2 answers CANDIDATE; it says nothing yet"):
        P.ask("v1", 3)
    P.ask("v1", 2)
    assert json.loads(f.read_text())["2"]["x"] == 1.5 and json.loads(f.read_text())["2"]["y"] is True
    with pytest.raises(SystemExit, match="it says NOT A CANDIDATE"):
        P.ask("v1", 3)
    say["2"] = "CANDIDATE"; P.ask("v1", 2); P.ask("v1", 3); say["4"] = "TOO EARLY"; P.ask("v1", 4); say["4"] = "CONFIRMED"
    assert P.ask("v1", 4)["answer"] == "CONFIRMED"                                              # too early: asked again; then once
    with pytest.raises(SystemExit, match="taken once"):
        P.ask("v1", 4)


def test_a_version_s_unused_days_start_after_what_it_read_and_never_pass_12_months(tmp_path, monkeypatch):
    monkeypatch.setattr(P.up, "PORTFOLIOS", tmp_path); (tmp_path / "v1").mkdir(); f = tmp_path / "v1" / "portfolio.json"
    f.write_text("{}"); assert P.unused_from("v1", dt.date(2026, 12, 22)) == "2026-08-31"        # built before the field existed
    f.write_text(json.dumps({"research_to": "2026-12-31"})); assert P.unused_from("v1", dt.date(2028, 2, 1)) == "2027-02-01"


def test_on_the_joined_prices_the_history_counts_spots_days_too(tmp_path, monkeypatch):
    (tmp_path / "joined").mkdir()
    day = lambda k: (dt.date(2026, 5, 4) - dt.timedelta(days=k)).isoformat()
    (tmp_path / "krakenfutures_AUSD_analytics_1d.csv").write_text("d\n" + "".join(f"{day(k)}\n" for k in range(100, 0, -1)))
    (tmp_path / "joined" / "kraken_AUSD_1d.csv").write_text("d\n" + "".join(f"{day(k)} 00:00:00,1\n" for k in range(400, 0, -1)))
    monkeypatch.delenv("PRICE_SERIES", raising=False)
    assert T.history(["AUSD"], dt.date(2026, 5, 4), tmp_path) == (100, "AUSD")
    monkeypatch.setenv("PRICE_SERIES", "joined")
    assert T.history(["AUSD"], dt.date(2026, 5, 4), tmp_path) == (400, "AUSD")


class _Book:
    """A book of one strategy on two coins, charged like `portfolio_book.Book`: the return minus the share traded x the venue's cost."""
    def __init__(self, k):
        rng = np.random.default_rng(2); ix = pd.MultiIndex.from_product([DAY[:600], ["AUSD", "BUSD"]], names=["day", "coin"])
        r = pd.DataFrame({"s": rng.normal(.0005, .01, len(ix))}, ix); r.iloc[1::2] *= 2
        self.R, self.P, self.weights, self.coins = r * k, pd.DataFrame(1.0, ix, ["s"]) * k, {"s": .5}, ["A", "B"]
        self.k, self.coin, self.file = k, np.array([c[:-3] for c in ix.get_level_values("coin")]), {"sizing_source": {"accepted_fall": .40}}
        self.venue = {c: {"fee": .0005, "spread": .0002, "slip25": .0001, "slip250": .0002, "step": 1} for c in self.coins}

    def daily(self):
        cost = np.array([self.venue[c]["fee"] + .5 * self.venue[c]["spread"] + self.venue[c]["slip25"] for c in self.coin])
        return ((self.R.s * .5 - .1 * self.k * cost) * self.m).groupby(level="day").mean()


def test_both_versions_are_compared_at_the_same_risk_with_one_cost_set_for_the_return_and_the_fall(monkeypatch):
    import portfolio_book as pb                                                                                     # it finds backtest
    import backtest as bt
    monkeypatch.setattr(bt, "engine_cost", lambda c: .0040)
    fall = lambda b: pb.measures(b.daily())["worst_fall"]
    for costs in ("measured", "engine"):
        (one, f), (three, g) = P.at_same_risk(_Book(1), costs), P.at_same_risk(_Book(3), costs)      # the same strategy, positions three times larger
        assert np.allclose(one.daily(), three.daily(), atol=1e-4) and not f["coins_without_record"]
        assert fall(one) == pytest.approx(.20, abs=.03) and fall(three) == pytest.approx(fall(one), abs=.001)            # about half the accepted fall, as traded
    dear, cheap = P.at_same_risk(_Book(1), "engine")[1], P.at_same_risk(_Book(1), "measured")[1]
    assert dear["max_drawdown_factor"] < cheap["max_drawdown_factor"]                                              # dearer trades, a deeper fall, a smaller size


def test_the_fills_name_the_cost_set_they_are_near_or_none():
    import fills_cost as F
    rng = np.random.default_rng(3); n = 400; side = rng.choice([-1, 1], n); sets = {"AUSD": .0016}, {"AUSD": .0009}

    def f(swing, first_hour=0.0):
        d = pd.DataFrame({"hour": np.arange(n) // 2, "coin": "AUSD", "order": side, "filled": 1.0, "mark": 100.0, "price": 100 * (1 + side * .0004 + rng.normal(0, swing, n))})
        if first_hour:
            d.loc[d.hour == 0, ["filled", "order", "price"]] = [150.0, 1, 100 * (1 + first_hour)]
        return F.cost_of_fills(d, .0005)
    x = F.answer(f(.0005), *sets)
    assert x["real"] == pytest.approx(.0009, abs=.0001) and x["answer"] == "measured" and x["hours"] == 200          # a sale below the price costs, like a purchase above
    assert F.answer(f(.02), *sets)["answer"] is None                                                                # too noisy to tell
    y = F.answer(f(.0001, first_hour=.0030), *sets)
    assert y["without_each_largest_hour"]["0"] == "measured" and y["answer"] is None                               # one hour alone decides: cannot tell
    g = pd.DataFrame({"hour": [1, 1], "coin": "AUSD", "order": [1, 1], "filled": [0.0, 1.0], "mark": 100.0, "price": [np.nan, 100.0]})
    assert len(F.cost_of_fills(g, 0)) == 1                                                                           # a refused order paid nothing
