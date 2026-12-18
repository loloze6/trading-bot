"""The run's other coins in the live run (2026-12-18; data/other_coins.py, live/portfolio_run.py other_coins_rows,
the instance's pushed feed rows: DataManager.push_feed_rows). A strategy that reads the other coins of its run's list
(the portfolio's coins) runs live as its backtest runs it, from the candles the run already fetches for its coins: no
other coin is fetched. A portfolio that reads no other coin is untouched (the other live tests, unchanged).

  1. refusals: a strategy needing only the other coins is accepted; any other feed is still refused
  2. backtest mode, bars 1h, continuous: every instance's record equals the engine's (the proof's Test 2, `engine`)
  3. mock mode: only the portfolio's coins are fetched and recorded; the run replays identically (proof `replay`)
  4. paper mode on a simulated clock: no candle and no row of the other coins given before its hour or bar has ended;
     it replays identically (proof `paper`)
  5. the DataManager: a live pushed row is attached as the backtest attaches it; a bar with no row yet gets NaN
  6. a late last hour of the traded coin's own bar: its row comes with that candle
  7. another coin with no candle (late, delisted): live gives the backtest's frame with the same bars missing
"""
import json
import shutil
import sys
from pathlib import Path

import pandas as pd
import pytest

BOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BOT))
sys.path.insert(0, str(BOT / "tests"))

from test_live_portfolio import V8, Clock, FakeKraken  # noqa: E402

READS = BOT / "tests" / "fixtures" / "other_coins" / "reads_the_other_coins_1d.json"
STEPS = {"BTCUSD": 0.0001, "ETHUSD": 0.001, "XRPUSD": 1.0}


def _portfolio(tmp_path, configs, coins=tuple(STEPS)):
    folder = tmp_path / "pf"
    (folder / "strategies").mkdir(parents=True)
    strategies = []
    for path, bar in configs:
        shutil.copyfile(path, folder / "strategies" / Path(path).name)
        strategies.append({"config": f"strategies/{Path(path).name}", "bar": bar, "weight": 0.5})
    (folder / "portfolio.json").write_text(json.dumps({"coins": list(coins), "strategies": strategies}))
    return folder / "portfolio.json"


class ListKraken(FakeKraken):
    """FakeKraken serving the portfolio's coins from the local hourly files, and counting the coins asked."""

    def __init__(self):
        self.df, self.asked = {}, set()
        for s in STEPS:
            d = pd.read_csv(BOT / "local_data" / f"kraken_{s}_1h.csv",
                            usecols=["timestamp", "open", "high", "low", "close", "volume"], parse_dates=["timestamp"])
            d["ms"] = d["timestamp"].astype("int64") // 1_000_000
            self.df[f"{s[:-3]}/USD:USD"] = d

    def fetch_ohlcv(self, symbol, timeframe, since=None, limit=2000):
        self.asked.add(symbol)
        return super().fetch_ohlcv(symbol, timeframe, since, limit)


class ClockedListKraken(ListKraken):
    def __init__(self, clock):
        super().__init__()
        self.clock = clock

    def fetch_ohlcv(self, symbol, timeframe, since=None, limit=2000):
        self.asked.add(symbol)
        now_ms = int(self.clock().value // 1_000_000)
        d = self.df[symbol]
        rows = d[(d["ms"] >= since - since % 3_600_000) & (d["ms"] <= now_ms)].head(limit)
        return rows[["ms", "open", "high", "low", "close", "volume"]].values.tolist()


# ---- 1. refusals -----------------------------------------------------------------------------------------------
def test_a_strategy_reading_only_the_other_coins_is_accepted_and_other_feeds_are_still_refused(tmp_path):
    from live import portfolio as pf
    p = pf.load(_portfolio(tmp_path / "a", [(READS, "1d")]))
    assert [s.name for s in p.strategies] == ["reads_the_other_coins_1d"]
    funding = tmp_path / "funding_1d.json"
    cfg = json.loads(READS.read_text())
    cfg["strategies"]["regimes"]["trending"]["components"].append(
        {"id": "f", "class": "strategies.strategy_components.FundingRateComponent", "params": {}, "weight": 0.1,
         "transforms": [{"op": "standardise", "params": {"window": 60, "min_periods": 20}}]})
    funding.write_text(json.dumps(cfg))
    with pytest.raises(pf.PortfolioError, match=r"needs aux feeds \['funding_rate'\]"):
        pf.load(_portfolio(tmp_path / "b", [(funding, "1d")]))


# ---- 2. backtest mode: the instances equal the engine -----------------------------------------------------------
@pytest.mark.skipif(not (BOT / "local_data" / "kraken_BTCUSD_1h.csv").exists(), reason="data missing")
@pytest.mark.timeout(900)
def test_the_backtest_mode_gives_the_engines_records(tmp_path):
    from live.portfolio_run import run_backtest_mode
    from live.proof.portfolio_proof import main as proof
    run = run_backtest_mode(_portfolio(tmp_path, [(READS, "1d")]), "others", "1h", "continuous", "w28", 10_000, STEPS,
                            root=tmp_path / "runs")
    record = pd.read_csv(next(run.rglob("records/*/BTCUSD/record.csv")))
    assert record["forecast"].abs().gt(0).any(), "the strategy never forecast: the test proves little"
    assert proof(run, "engine")


# ---- 3. mock mode -------------------------------------------------------------------------------------------------
@pytest.mark.skipif(not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(), reason="data missing")
@pytest.mark.timeout(900)
def test_a_mock_run_fetches_only_its_own_coins_and_replays_identically(tmp_path):
    from live.portfolio_run import run_mock_mode
    from live.proof.portfolio_proof import main as proof
    kraken = ListKraken()
    run = run_mock_mode(_portfolio(tmp_path, [(READS, "1d")]), "mock", 20, 10_000, STEPS, kraken,
                        now=pd.Timestamp("2025-06-10 13:27:11"), root=tmp_path / "runs")
    recorded = {p.stem for p in (run / "session_01" / "candles").glob("*.csv")}
    assert recorded == set(STEPS)                                   # no coin beyond the portfolio's own
    assert kraken.asked == {f"{s[:-3]}/USD:USD" for s in STEPS}
    assert proof(run, "replay", 0.0005, 0.005)


def test_a_portfolio_reading_no_other_coin_fetches_only_its_coins(tmp_path):
    from live.portfolio_run import run_mock_mode
    v8 = json.loads((V8 / "portfolio.json").read_text())
    keep = next(s for s in v8["strategies"] if Path(s["config"]).name.startswith("074-01"))
    run = run_mock_mode(_portfolio(tmp_path, [(V8 / keep["config"], "1d")], coins=("BTCUSD", "ETHUSD")), "mock", 3,
                        10_000, STEPS, FakeKraken(), now=pd.Timestamp("2025-06-10 13:27:11"), root=tmp_path / "runs")
    assert {p.stem for p in (run / "session_01" / "candles").glob("*.csv")} == {"BTCUSD", "ETHUSD"}


# ---- 4. paper mode on a simulated clock -------------------------------------------------------------------------
@pytest.mark.skipif(not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(), reason="data missing")
@pytest.mark.timeout(900)
def test_a_paper_run_gives_no_row_of_the_other_coins_before_its_bar_ends_and_replays_identically(tmp_path):
    from live.portfolio_paper import PaperRun
    from live.proof.portfolio_proof import main as proof
    clock = Clock("2025-05-20 14:20:07")
    kraken = ClockedListKraken(clock)
    run = PaperRun(_portfolio(tmp_path, [(READS, "1d")]), "paper", kraken,
                   lambda: {"total": 10_000.0, "positions": {c: 0.0 for c in STEPS}}, STEPS,
                   clock=clock, sleep=clock.sleep, root=tmp_path / "runs")
    early = []
    original = run._feed

    def checked(h):
        original(h)
        for u in run.instances:
            given = u.inst.data_manager._live_feed_rows.get("other_close_1")
            if given is not None and len(given):
                end = given["timestamp"].iloc[-1] + pd.Timedelta(days=1)
                if end > clock():
                    early.append((u.coin, end, clock()))
    run._feed = checked
    run.run(max_cycles=24 * 6)
    assert not early, f"a row of the other coins given before its bar ended: {early[:3]}"
    assert kraken.asked == {f"{s[:-3]}/USD:USD" for s in STEPS}     # no coin beyond the portfolio's own
    assert proof(run.run_dir, "paper")


# ---- 5. the DataManager --------------------------------------------------------------------------------------------
def test_a_pushed_row_is_attached_at_its_bar_and_a_bar_without_one_gets_nan():
    from data.data_manager import DataManager
    dm = DataManager(["XUSD"], interval_seconds=86400, mode="live")
    dm.register_feed("other_close_1", fetcher=None, window_seconds=86400, agg="last", fill="none")
    t = pd.date_range("2025-01-01", periods=3, freq="D")
    dm.push_feed_rows("other_close_1", pd.DataFrame({"timestamp": t[:2], "other_close_1": [10.0, 11.0]}))
    out = dm._attach_aux_columns("XUSD", pd.DataFrame({"timestamp": t, "close": [1.0, 2.0, 3.0]}))
    assert out["other_close_1"].iloc[0] == 10.0 and out["other_close_1"].iloc[1] == 11.0
    assert pd.isna(out["other_close_1"].iloc[2])                    # no row for that bar yet: NaN, not 11.0
    assert dm.push_feed_rows("other_close_1", pd.DataFrame({"timestamp": t[:2], "other_close_1": [9.0, 9.0]})) == 0
    dm.push_feed_rows("other_close_1", pd.DataFrame({"timestamp": t[2:], "other_close_1": [12.0]}))
    out = dm._attach_aux_columns("XUSD", pd.DataFrame({"timestamp": t, "close": [1.0, 2.0, 3.0]}))
    assert list(out["other_close_1"]) == [10.0, 11.0, 12.0]           # a new push is seen (the grid is rebuilt)
    with pytest.raises(RuntimeError):
        DataManager(["XUSD"], interval_seconds=86400, mode="backtest").push_feed_rows("other_close_1", None)


# ---- 6. a late candle of the traded coin (review, 2026-12-17) -------------------------------------------------------
def test_a_bar_whose_own_last_hour_is_late_gets_its_row_when_that_candle_comes():
    """Paper mode, a 4h bar 08:00-12:00 of ETH whose 11:00 candle is still missing at 12:00: no row of the other coins
    for it then; at 13:00, the candle in, the row of the complete bar."""
    from types import SimpleNamespace
    import numpy as np
    from live.portfolio_paper import PaperRun
    from live.portfolio_run import _with_end, other_coins_rows

    ts = pd.date_range("2025-06-01", "2025-06-03 13:00", freq="h", inclusive="left")

    def candles(seed):
        c = 100 * np.exp(np.cumsum(np.random.default_rng(seed).normal(0, 0.01, len(ts))))
        return _with_end(pd.DataFrame({"timestamp": ts, "open": c, "high": c, "low": c, "close": c, "volume": 1.0}), 3600)

    btc, eth = candles(1), candles(2)
    upto = lambda d, h: d[d["_end"] <= h].reset_index(drop=True)
    late = upto(eth, pd.Timestamp("2025-06-03 12:00"))
    late = late[late["timestamp"] != pd.Timestamp("2025-06-03 11:00")].reset_index(drop=True)
    u = SimpleNamespace(coin="ETHUSD", rows=late, feeds=pd.DataFrame(columns=["timestamp"]),
                        strategy=SimpleNamespace(interval=14400))
    run = SimpleNamespace(instances=[u], p=SimpleNamespace(coins=["BTCUSD", "ETHUSD"]),
                          candles={"BTCUSD": upto(btc, pd.Timestamp("2025-06-03 12:00")), "ETHUSD": late})
    run._other_coins = lambda *a: PaperRun._other_coins(run, *a)
    u.feeds = run._other_coins("ETHUSD", 14400, pd.Timestamp("2025-06-02"), pd.Timestamp("2025-06-03 08:00"))
    PaperRun._extend_other_coins(run, pd.Timestamp("2025-06-03 12:00"))
    assert u.feeds["timestamp"].iloc[-1] == pd.Timestamp("2025-06-03 04:00")   # bar 08:00 not given yet
    u.rows = upto(eth, pd.Timestamp("2025-06-03 13:00"))                           # the 11:00 and 12:00 candles in
    run.candles = {"BTCUSD": upto(btc, pd.Timestamp("2025-06-03 13:00")), "ETHUSD": u.rows}
    PaperRun._extend_other_coins(run, pd.Timestamp("2025-06-03 13:00"))
    row = u.feeds[u.feeds["timestamp"] == pd.Timestamp("2025-06-03 08:00")]
    full = other_coins_rows("ETHUSD", ["BTCUSD", "ETHUSD"], 14400, {"BTCUSD": btc, "ETHUSD": eth}.get,
                            pd.Timestamp("2025-06-02"), pd.Timestamp("2025-06-03 12:00"))
    want = full[full["timestamp"] == pd.Timestamp("2025-06-03 08:00")]
    assert len(row) == 1
    for c in ("other_open_1", "other_high_1", "other_low_1", "other_close_1", "other_volume_1"):
        assert row[c].iloc[0] == want[c].iloc[0]


# ---- 7. another coin with no candle (a late feed, a delisting): the backtest's frame with the same bars missing ----
def test_another_coin_without_candles_gives_live_the_backtest_s_frame_for_a_missing_coin(monkeypatch):
    """Live builds the other coins from the candles it fetched (portfolio_run.other_coins_rows); the backtest from the
    files (data/other_coins.py). DOGE without candles on one day (a late feed) and from a later day on (a delisting):
    live, fed the candles without them, gives exactly the backtest's frame with the same bars missing from DOGE's file;
    those days DOGE has no values."""
    from data import other_coins as O
    from data.data_manager import DataManager
    from live.portfolio_run import other_coins_rows
    late, gone = pd.Timestamp("2023-03-10"), pd.Timestamp("2023-03-20")
    start, end = "2023-03-01", "2023-03-31"
    coin_list = ["BTCUSD", "ETHUSD", "DOGEUSD"]

    def cut(symbol, rows):
        if symbol != "DOGEUSD":
            return rows
        ts = pd.to_datetime(rows["timestamp"])
        return rows[(ts.dt.normalize() != late) & (ts < gone)].reset_index(drop=True)

    def candles(symbol):                     # what live fetched: the local daily candles, DOGE's cut
        dm = DataManager([symbol], interval_seconds=86400, mode="backtest", fetch_interval_seconds=86400)
        return cut(symbol, dm.fetch_historical_data(symbol, "2023-02-25", end, exchange="kraken"))

    live = other_coins_rows("ETHUSD", coin_list, 86400, candles, start, end)
    real = O.coin_bars
    monkeypatch.setattr(O, "coin_bars", lambda s, *a, **k: cut(s, real(s, *a, **k)))
    backtest = O.other_coins_frame("ETHUSD", coin_list, start, end, 86400, "kraken")
    pd.testing.assert_frame_equal(live, backtest)
    doge = live.set_index("timestamp")["other_close_2"]
    assert pd.isna(doge[late]) and doge[doge.index >= gone].isna().all() and doge.notna().sum() == 18
