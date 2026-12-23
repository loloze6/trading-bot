"""The bot on the joined prices (live/candles.py; live/tools/warm_up_history.py; live_preparation/02_market_data.md):
Kraken Futures' price with Kraken spot's volume, its history from the portfolio's folder, then the run's own sessions,
then the exchange. The proof that matters: what a paper run decided on is, hour for hour, the backtest's joined file."""
import datetime
import json
import os
import shutil
import sys
from pathlib import Path

import pandas as pd
import pytest

BOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BOT))
sys.path.insert(0, str(BOT / "tests"))

from live import candles, kraken, portfolio as pf  # noqa: E402
from test_live_portfolio import Clock  # noqa: E402

LOCAL = BOT / "local_data"
V8 = BOT / "portfolios" / "v8_12coins"
STEPS = {"BTCUSD": 0.0001, "ETHUSD": 0.001}
T0 = pd.Timestamp("2030-01-01")          # synthetic candles; any date
needs_data = pytest.mark.skipif(not V8.exists() or not (LOCAL / "krakenfutures_ETHUSD_price_1h.csv").exists(),
                                reason="test portfolio or data missing")


class Market:
    """fetch_ohlcv of one market from hourly rows per symbol, up to the clock, the forming hour included."""

    def __init__(self, frames, clock, page=2000):
        self.df = {s: d.assign(ms=d["timestamp"].astype("datetime64[ns]").astype("int64") // 1_000_000)
                   for s, d in frames.items()}
        self.clock, self.page, self.down, self.behind = clock, page, lambda t: False, lambda t: False

    def fetch_ohlcv(self, symbol, timeframe, since=None, limit=None):
        now = self.clock()
        if self.down(now):
            raise ConnectionError("no answer")
        d = self.df[symbol]
        d = d[(d["ms"] >= since) & (d["ms"] <= pd.Timestamp(now).value // 1_000_000)]
        if self.behind(now):
            d = d[d["timestamp"] < now.floor("h") - candles.HOUR]
        d = d.tail(self.page) if self.page < 2000 else d.head(self.page)      # spot gives the last ones it has
        return d[["ms", "open", "high", "low", "close", "volume"]].values.tolist()


def hours(n, volume, start=T0):
    t = pd.date_range(start, periods=n, freq="h")
    return pd.DataFrame({"timestamp": t, "open": 1.0, "high": 2.0, "low": 0.5, "close": [1 + i / 1000 for i in range(n)],
                         "volume": [float(volume + i) for i in range(n)]})


def small(tmp_path, stored, now, n=2000):
    """A joined source on synthetic hours: `stored` hours in the folder, price volume 1000+, spot volume 0+."""
    (tmp_path / "history").mkdir()
    spot = hours(n, 0)
    hours(stored, 0).to_csv(tmp_path / "history" / "BTCUSD.csv.gz", index=False)
    clock = Clock(now)
    return (Market({"BTC/USD:USD": hours(n, 1000)}, clock), Market({"BTC/USD": spot}, clock, page=721), clock)


def test_history_is_the_file_then_the_exchange_with_spots_volume(tmp_path):
    fut, spot, clock = small(tmp_path, 100, T0 + datetime.timedelta(hours=300, minutes=5))
    rows = candles.Joined(fut, spot, tmp_path).history("BTCUSD", T0 + datetime.timedelta(hours=10), clock())
    want = hours(300, 0).iloc[10:].reset_index(drop=True)
    pd.testing.assert_frame_equal(rows, want, check_dtype=False)         # no hour missing, none twice, the forming one out


def test_a_history_that_begins_after_the_day_asked_is_said(tmp_path, monkeypatch):
    said = []; monkeypatch.setattr(candles.logger, "warning", said.append)
    fut, spot, clock = small(tmp_path, 100, T0 + datetime.timedelta(hours=300, minutes=5))
    j = candles.Joined(fut, spot, tmp_path)
    full = j.history("BTCUSD", T0, clock()); assert not said
    assert len(j.history("BTCUSD", T0 - datetime.timedelta(days=9), clock())) == len(full) and "begins at" in said[0]      # the same rows, and said


def test_a_restart_continues_from_what_the_run_recorded(tmp_path):
    fut, spot, clock = small(tmp_path, 100, T0 + datetime.timedelta(hours=1500))
    source = candles.Joined(fut, spot, tmp_path)
    with pytest.raises(candles.HistoryMissing, match="more than 30 days"):       # 1,400 hours: beyond spot's candles
        source.history("BTCUSD", T0, clock())
    session = tmp_path / "session_01" / "candles"
    session.mkdir(parents=True)
    hours(1000, 0).iloc[50:].to_csv(session / "BTCUSD.csv", index=False)
    for cut in ("", "2030-02-11 1", "2030-02-11 16:00:00,1.0,2.0"):       # stopped cleanly; a crash as it wrote a line
        with open(session / "BTCUSD.csv", "a") as f:
            f.write(cut)
        rows = candles.Joined(fut, spot, tmp_path, [tmp_path / "session_01"]).history("BTCUSD", T0, clock())
        pd.testing.assert_frame_equal(rows, hours(1500, 0), check_dtype=False)
        hours(1000, 0).iloc[50:].to_csv(session / "BTCUSD.csv", index=False)


def test_a_coin_without_its_history_is_refused(tmp_path):
    with pytest.raises(candles.HistoryMissing, match="warm_up_history"):
        candles.Joined(None, None, tmp_path).history("BTCUSD", T0, T0)


def test_an_hour_waits_for_its_volume_and_one_without_a_trade_has_0(tmp_path):
    fut, spot, clock = small(tmp_path, 100, T0 + datetime.timedelta(hours=300, seconds=3))
    source, since = candles.Joined(fut, spot, tmp_path), T0 + datetime.timedelta(hours=297)
    d = spot.df["BTC/USD"]
    spot.df["BTC/USD"] = d[d["timestamp"] != T0 + datetime.timedelta(hours=298)]           # nobody traded on spot
    assert list(source.new("BTCUSD", since, clock())["volume"]) == [297, 0, 299]
    spot.behind = lambda t: True                                                     # the last hour not there yet
    assert list(source.new("BTCUSD", since, clock())["timestamp"]) == [since]
    spot.down = lambda t: True
    none = source.new("BTCUSD", since, clock())
    assert none.empty and list(none.columns) == kraken.COLUMNS


def test_the_field_is_joined_or_absent(tmp_path):
    doc = json.loads((V8 / "portfolio.json").read_text())
    shutil.copytree(V8 / "strategies", tmp_path / "strategies")
    f = tmp_path / "portfolio.json"
    f.write_text(json.dumps(doc))
    p = pf.load(f)
    assert p.price_series is None and "price_series" not in p.sizing_record() and "prices" not in p.sizing_line()
    assert isinstance(candles.source(p, "exchange", None, tmp_path), candles.Futures)
    f.write_text(json.dumps(dict(doc, price_series="joined")))
    assert pf.load(f).sizing_record()["price_series"] == "joined"
    f.write_text(json.dumps(dict(doc, price_series="spot")))
    with pytest.raises(pf.PortfolioError, match="price_series"):
        pf.load(f)


# ---- a paper run on the joined prices ----------------------------------------------------------------------------
@pytest.fixture(scope="module")
def joined(tmp_path_factory):
    """BTC's and ETH's joined hourly files, made by the tool from this machine's files."""
    from tools.join_kraken_prices import build
    data = tmp_path_factory.mktemp("data")
    shutil.copyfile(LOCAL / "coverage.yaml", data / "coverage.yaml")
    for c in STEPS:
        for n in (f"kraken_{c}_1h.csv", f"krakenfutures_{c}_price_1h.csv"):
            os.symlink(LOCAL / n, data / n)
        build(c, data)
    return data / "joined"


def read(path):
    return pd.read_csv(path, usecols=kraken.COLUMNS, parse_dates=["timestamp"])[kraken.COLUMNS]


def paper(tmp_path, joined, start, history_end):
    """A paper run of three v8 strategies, one of them read on volume where v8 has one, its history cut at `history_end`."""
    from live.portfolio_paper import PaperRun
    from live.tools.warm_up_history import write
    folder = tmp_path / "pf"
    (folder / "strategies").mkdir(parents=True)
    doc = json.loads((V8 / "portfolio.json").read_text())
    keep = [s for s in doc["strategies"] if Path(s["config"]).name.startswith(("074-01", "018-05"))
            or "volume" in (V8 / s["config"]).read_text().lower()][:4]
    for s in keep:
        shutil.copyfile(V8 / s["config"], folder / s["config"])
    (folder / "portfolio.json").write_text(json.dumps(dict(doc, coins=list(STEPS), strategies=keep, price_series="joined")))
    cut = tmp_path / "cut"
    cut.mkdir()
    for c in STEPS:
        d = pd.read_csv(joined / f"kraken_{c}_1h.csv", dtype=str)
        d[d["timestamp"] < history_end].to_csv(cut / f"kraken_{c}_1h.csv", index=False)
    write(folder, cut)
    clock = Clock(start)
    fut = Market({f"{c[:-3]}/USD:USD": futures(c) for c in STEPS}, clock)
    spot = Market({f"{c[:-3]}/USD": read(LOCAL / f"kraken_{c}_1h.csv") for c in STEPS}, clock, page=721)

    def run():
        return PaperRun(folder / "portfolio.json", "paper", fut, lambda: {"total": 10_000.0, "positions": dict.fromkeys(STEPS, 0.0)},
                        STEPS, clock=clock, sleep=clock.sleep, root=tmp_path / "runs", spot=spot)
    return run, clock, fut, spot


def futures(coin):
    """The venue's candles, with a volume of its own the bot must not read."""
    d = pd.read_csv(LOCAL / f"krakenfutures_{coin}_price_1h.csv", parse_dates=["timestamp"])
    return d.assign(volume=-1.0)


@needs_data
@pytest.mark.timeout(900)
def test_a_paper_run_decides_on_the_backtests_joined_file_restarts_on_it_and_replays_identically(tmp_path, joined, monkeypatch):
    monkeypatch.setenv("PRICE_SERIES", "spot")        # the proof sets the run's series for its process: given back at the end
    from live.proof.portfolio_proof import main as proof
    make, clock, fut, spot = paper(tmp_path, joined, "2025-05-20 14:20:07", "2025-05-01")
    spot.behind = lambda t: t < pd.Timestamp("2025-05-21 03:59:00") and t > pd.Timestamp("2025-05-21 01:00:00")
    alerts, runs = [], []
    for n in range(2):
        run = make()
        original = run._alerts
        run._alerts = lambda h, f=original, r=run: (f(h), alerts.extend(
            (h, b) for b in json.loads((r.run_dir / "alerts.json").read_text())["broken"]))
        run.run(max_cycles=36)
        clock.sleep(3600 * 24 * 2 if n == 0 else 0)                       # three days stopped, then a restart
        runs.append(run)
    for run in runs:
        for c in STEPS:
            got, all_ = read(run.dir / "candles" / f"{c}.csv"), read(joined / f"kraken_{c}_1h.csv")
            want = all_[(all_["timestamp"] >= got["timestamp"].iloc[0]) & (all_["timestamp"] <= got["timestamp"].iloc[-1])]
            assert len(got) > 24 * 90
            pd.testing.assert_frame_equal(got, want.reset_index(drop=True))
    late = [h for h, b in alerts if "no complete candle" in b]            # said from the second late hour, over when it comes
    assert sorted(set(late)) == [pd.Timestamp("2025-05-21 02:00"), pd.Timestamp("2025-05-21 03:00")]
    assert json.loads((runs[0].dir / "session.json").read_text())["price_series"] == "joined"
    assert proof(runs[0].run_dir, "paper") is not None
    p1 = json.loads((runs[0].run_dir / "proof.json").read_text())["p1"]
    assert p1 and all(r["identical"] for r in p1)
