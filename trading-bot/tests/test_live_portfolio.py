"""The portfolio run (live/portfolio.py, live/sim_account.py, live/portfolio_run.py; live_preparation/02_*.md).

Hand values for the arithmetic (scale, target, order), the portfolio file's refusals, the simulated account, and one
small run on the research's files whose records must equal the research's own (Test 1's mechanism, P1 to P3).
"""
import json
import shutil
import sys
from pathlib import Path

import pytest

BOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BOT))

from live import portfolio as pf  # noqa: E402
from live.sim_account import SimulatedAccount  # noqa: E402

V8 = BOT / "portfolios" / "v8_12coins"


# ---- the arithmetic (02_slice.md, 02_target_per_coin.md: the BTC example) ----------------------------------------
def test_scale_is_real_money_over_the_record_value():
    # account 10,000, 25 coins: BTC's slice 400; weight 0.2: 80 USD; record worth 900: scale 80 / 900
    assert pf.scale(0.2, 10_000, 25, 900) == pytest.approx(80 / 900)
    assert pf.scale(0.2, 10_000, 25, 0) == 0.0


def test_target_adds_the_scaled_holdings_shorts_negative():
    # 077-01: 0.1067 x 0.0136 BTC bought; 074-01: 0.0889 x 0.0082 BTC sold short; 001-01 nothing
    holdings = [((1 / 3) * 400 / 1250, 750 / 55000), (80 / 900, -450 / 55000), (40 / 1100, 0.0)]
    assert pf.target(holdings) * 55000 == pytest.approx(80 - 40, abs=0.01)


@pytest.mark.parametrize("tgt,pos,step,expected", [
    (0.00145, 0.00073, 0.0001, 0.0007),     # buy 0.00072 -> nearest step 0.0007
    (0.00149, 0.00073, 0.0001, 0.0008),     # buy 0.00076 -> 0.0008
    (0.00075, 0.00073, 0.0001, 0.0),        # 0.00002: no order
    (-0.01, 0.02, 0.01, -0.03),             # from long to short in one order
    (1234.0, 0.0, 1000.0, 1000.0),          # PEPE's step of 1,000 coins
])
def test_order_is_the_difference_rounded_to_the_nearest_step(tgt, pos, step, expected):
    assert pf.order(tgt, pos, step) == expected


# ---- the portfolio file (02_portfolio_config.md, "Refused at start") ----------------------------------------------
def _portfolio(tmp_path, coins, strategies):
    (tmp_path / "strategies").mkdir(exist_ok=True)
    cfg = next((V8 / "strategies").glob("001-01*.json"))
    shutil.copyfile(cfg, tmp_path / "strategies" / "s.json")
    p = tmp_path / "portfolio.json"
    p.write_text(json.dumps({"coins": coins, "strategies": strategies}))
    return p


@pytest.mark.skipif(not V8.exists(), reason="test portfolio missing")
def test_a_valid_portfolio_loads(tmp_path):
    p = pf.load(_portfolio(tmp_path, ["BTCUSD", "ETHUSD"],
                           [{"config": "strategies/s.json", "bar": "1d", "weight": 0.1}]))
    assert p.n_coins == 2 and p.strategies[0].interval == 86400 and p.strategies[0].weight == 0.1


@pytest.mark.skipif(not V8.exists(), reason="test portfolio missing")
def test_every_cause_is_listed_when_refused(tmp_path):
    path = _portfolio(tmp_path, ["BTC", "ETHUSD", "ETHUSD"],
                      [{"config": "strategies/s.json", "bar": "2h", "weight": 0},
                       {"config": "strategies/missing.json", "bar": "1d", "weight": 0.1}])
    with pytest.raises(pf.PortfolioError) as e:
        pf.load(path)
    msg = str(e.value)
    for cause in ["'BTC': not <COIN>USD", "a coin is given twice", "bar '2h'", "weight 0 is not above 0",
                  "missing.json not found"]:
        assert cause in msg


# ---- the size (live_preparation/03_size.md) ------------------------------------------------------------------------
def test_the_size_multiplies_the_real_money():
    # account 10,000, 20 coins, weight 0.1: 50 USD at size 1, 25 at 0.5, 100 at 2; record worth 1,000
    assert pf.scale(0.1, 10_000, 20, 1000) == pytest.approx(50 / 1000)
    assert pf.scale(0.1, 10_000, 20, 1000, size=0.5) == pytest.approx(25 / 1000)
    assert pf.scale(0.1, 10_000, 20, 1000, size=2) == pytest.approx(100 / 1000)


@pytest.mark.skipif(not V8.exists(), reason="test portfolio missing")
def test_the_size_is_1_when_absent_and_read_when_given(tmp_path):
    strat = [{"config": "strategies/s.json", "bar": "1d", "weight": 0.1}]
    assert pf.load(_portfolio(tmp_path, ["BTCUSD"], strat)).size == 1.0
    p = tmp_path / "portfolio.json"
    p.write_text(json.dumps({"size": 0.5, "coins": ["BTCUSD"], "strategies": strat}))
    assert pf.load(p).size == 0.5


@pytest.mark.skipif(not V8.exists(), reason="test portfolio missing")
@pytest.mark.parametrize("size", [0, -1, "x", True, None])
def test_a_size_not_above_0_is_refused(tmp_path, size):
    _portfolio(tmp_path, ["BTCUSD"], [])
    p = tmp_path / "portfolio.json"
    p.write_text(json.dumps({"size": size, "coins": ["BTCUSD"],
                             "strategies": [{"config": "strategies/s.json", "bar": "1d", "weight": 0.1}]}))
    with pytest.raises(pf.PortfolioError) as e:
        pf.load(p)
    assert "size" in str(e.value)


# ---- the simulated account (02_execution.md) -----------------------------------------------------------------------
def test_simulated_account_fills_with_slippage_and_fee():
    acc = SimulatedAccount(10_000, ["BTCUSD"])
    fill = acc.fill("BTCUSD", 0.01, 100_000)
    assert fill["price"] == pytest.approx(100_000 * (1 + acc.slippage["BTCUSD"]))
    assert fill["fee"] == pytest.approx(0.01 * fill["price"] * acc.fee_rate)
    assert acc.position("BTCUSD") == 0.01
    assert acc.total({"BTCUSD": 100_000}) == pytest.approx(10_000 - 0.01 * (fill["price"] - 100_000) - fill["fee"])


# ---- a small run: two strategies (daily, hourly) on two coins, one research window ---------------------------------
@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_BTCUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(600)
def test_a_small_run_reproduces_the_research(tmp_path):
    from live.portfolio_run import run_backtest_mode
    from live.proof.portfolio_proof import main as proof
    folder = tmp_path / "pf"
    (folder / "strategies").mkdir(parents=True)
    doc = json.loads((V8 / "portfolio.json").read_text())
    keep = [s for s in doc["strategies"] if Path(s["config"]).name.startswith(("074-01", "018-05"))]
    for s in keep:
        shutil.copyfile(V8 / s["config"], folder / s["config"])
    (folder / "portfolio.json").write_text(json.dumps(dict(doc, coins=["BTCUSD", "ETHUSD"], strategies=keep)))
    run = run_backtest_mode(folder / "portfolio.json", "small", "own", "windows", "w28", 10_000,
                            {"BTCUSD": 0.0001, "ETHUSD": 0.001}, root=tmp_path / "runs")
    assert proof(run, "research", 0.0005, 0.005)


# ---- a small mock run: the exchange's candles served by a fake Kraken from the local hourly files ------------------
class FakeKraken:
    """fetch_ohlcv as Kraken answers it, from local_data/kraken_<COIN>_1h.csv, 2000 rows a page."""

    def __init__(self):
        import pandas as pd
        self.df = {}
        for c in ("BTC", "ETH"):
            d = pd.read_csv(BOT / "local_data" / f"kraken_{c}USD_1h.csv",
                            usecols=["timestamp", "open", "high", "low", "close", "volume"], parse_dates=["timestamp"])
            d["ms"] = d["timestamp"].astype("int64") // 1_000_000
            self.df[f"{c}/USD:USD"] = d

    def fetch_ohlcv(self, symbol, timeframe, since=None, limit=2000):
        d = self.df[symbol]
        rows = d[d["ms"] >= since - since % 3_600_000].head(limit)
        return rows[["ms", "open", "high", "low", "close", "volume"]].values.tolist()


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(600)
def test_a_small_mock_run_replays_identically(tmp_path):
    import pandas as pd
    from live.portfolio_run import run_mock_mode
    from live.proof.portfolio_proof import main as proof
    folder = tmp_path / "pf"
    (folder / "strategies").mkdir(parents=True)
    doc = json.loads((V8 / "portfolio.json").read_text())
    keep = [s for s in doc["strategies"] if Path(s["config"]).name.startswith(("074-01", "018-05"))]
    for s in keep:
        shutil.copyfile(V8 / s["config"], folder / s["config"])
    (folder / "portfolio.json").write_text(json.dumps(dict(doc, coins=["BTCUSD", "ETHUSD"], strategies=keep)))
    run = run_mock_mode(folder / "portfolio.json", "mock", 20, 10_000, {"BTCUSD": 0.0001, "ETHUSD": 0.001},
                        FakeKraken(), now=pd.Timestamp("2025-06-10 13:27:11"), root=tmp_path / "runs")
    candles = pd.read_csv(run / "session_01" / "candles" / "BTCUSD.csv", parse_dates=["timestamp"])
    assert candles["timestamp"].max() + pd.Timedelta(hours=1) <= pd.Timestamp("2025-06-10")   # nothing after the end
    assert proof(run, "replay", 0.0005, 0.005)


def test_closing_leaves_no_remainder_and_the_account_is_valued_between_starts():
    acc = SimulatedAccount(10_000, ["BTCUSD", "ETHUSD"])
    for q in (0.0045, 0.0029, -0.0002, -0.0072):          # fills whose float sum is not exactly 0
        acc.fill("BTCUSD", q, 100_000)
    assert acc.position("BTCUSD") == 0.0
    acc.fill("ETHUSD", 0.01, 3_000)
    assert acc.total({}) == pytest.approx(acc.cash + 0.01 * 3_000)   # a new start, no price yet: the last one seen


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_BTCUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
def test_parallel_instances_give_the_same_files_as_hour_by_hour(tmp_path):
    """The instances never read the account, so computing them first in worker processes, then running the cycle on
    their decisions, gives exactly the files of feeding them hour by hour (02_build.md)."""
    from live.portfolio_run import run_backtest_mode
    folder = tmp_path / "pf"
    (folder / "strategies").mkdir(parents=True)
    doc = json.loads((V8 / "portfolio.json").read_text())
    keep = [s for s in doc["strategies"] if Path(s["config"]).name.startswith(("074-01", "018-05"))]
    for s in keep:
        shutil.copyfile(V8 / s["config"], folder / s["config"])
    (folder / "portfolio.json").write_text(json.dumps(dict(doc, coins=["BTCUSD", "ETHUSD"], strategies=keep)))
    steps = {"BTCUSD": 0.0001, "ETHUSD": 0.001}
    runs = [run_backtest_mode(folder / "portfolio.json", f"r{w}", "own", "windows", "w28-w29", 10_000, steps,
                              root=tmp_path / "runs", workers=w) for w in (1, 2)]
    files = sorted(p.relative_to(runs[0]) for p in runs[0].rglob("*")
                   if p.is_file() and p.name not in ("session.json", "summary.md"))
    assert len(files) >= 15
    assert all((runs[0] / f).read_bytes() == (runs[1] / f).read_bytes() for f in files)


# ---- a paper run on a simulated clock: a fake Kraken serves the local hourly files up to the clock ----------------
class Clock:
    def __init__(self, t):
        import pandas as pd
        self.t = pd.Timestamp(t)

    def __call__(self):
        return self.t

    def sleep(self, seconds):
        import datetime
        self.t += datetime.timedelta(seconds=seconds)


class ClockedKraken(FakeKraken):
    """As Kraken: candles up to the clock, the forming one included (fetch_completed_candles drops it)."""

    def __init__(self, clock):
        super().__init__()
        self.clock = clock

    def fetch_ohlcv(self, symbol, timeframe, since=None, limit=2000):
        now_ms = int(self.clock().value // 1_000_000)
        d = self.df[symbol]
        rows = d[(d["ms"] >= since - since % 3_600_000) & (d["ms"] <= now_ms)].head(limit)
        return rows[["ms", "open", "high", "low", "close", "volume"]].values.tolist()


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
def test_a_paper_run_decides_on_the_clock_and_replays_identically(tmp_path):
    import pandas as pd
    from live.portfolio_paper import PaperRun
    from live.proof.portfolio_proof import main as proof
    folder = tmp_path / "pf"
    (folder / "strategies").mkdir(parents=True)
    doc = json.loads((V8 / "portfolio.json").read_text())
    keep = [s for s in doc["strategies"] if Path(s["config"]).name.startswith(("074-01", "018-05", "092-01"))]
    for s in keep:
        shutil.copyfile(V8 / s["config"], folder / s["config"])
    (folder / "portfolio.json").write_text(json.dumps(dict(doc, coins=["BTCUSD", "ETHUSD"], strategies=keep)))
    clock = Clock("2025-05-20 14:20:07")
    ex = ClockedKraken(clock)
    fed_late = []
    run = PaperRun(folder / "portfolio.json", "paper", ex,
                   lambda: {"total": 10_000.0, "positions": {"BTCUSD": 0.0, "ETHUSD": 0.0}},
                   {"BTCUSD": 0.0001, "ETHUSD": 0.001}, clock=clock, sleep=clock.sleep, root=tmp_path / "runs")
    original = run._feed

    def checked(h):
        original(h)
        for c, t in run.mark_time.items():
            if t > clock():
                fed_late.append((c, t, clock()))
    run._feed = checked
    run.run(max_cycles=24 * 10)
    assert not fed_late, f"a candle fed before its hour ended: {fed_late[:3]}"
    info = json.loads((run.dir / "session.json").read_text())
    assert info["cutoffs"] == {"1d": "2025-05-20 00:00:00", "1h": "2025-05-20 14:00:00", "4h": "2025-05-20 12:00:00"}
    coins = pd.read_csv(run.dir / "coins.csv")
    assert not coins["sent"].any()
    assert (coins["order"] != 0).any(), "no order computed: the test proves little"
    assert proof(run.run_dir, "paper")


# ---- the safety stop, the lock, SIGTERM (live_preparation/03_safety_stop.md, 03_operations.md) ---------------------
@pytest.mark.skipif(not V8.exists(), reason="test portfolio missing")
@pytest.mark.parametrize("stop_fall", [0, 1, -0.1, "x", True, None])
def test_a_stop_fall_not_between_0_and_1_is_refused(tmp_path, stop_fall):
    _portfolio(tmp_path, ["BTCUSD"], [])
    p = tmp_path / "portfolio.json"
    p.write_text(json.dumps({"stop_fall": stop_fall, "coins": ["BTCUSD"],
                             "strategies": [{"config": "strategies/s.json", "bar": "1d", "weight": 0.1}]}))
    with pytest.raises(pf.PortfolioError) as e:
        pf.load(p)
    assert "stop_fall" in str(e.value)


@pytest.mark.skipif(not V8.exists(), reason="test portfolio missing")
def test_no_stop_fall_means_no_safety_stop(tmp_path):
    p = pf.load(_portfolio(tmp_path, ["BTCUSD"], [{"config": "strategies/s.json", "bar": "1d", "weight": 0.1}]))
    assert p.stop_fall is None


def test_the_safety_stop_trips_at_the_fall_and_remembers_the_highest(tmp_path):
    from live import safety
    s = safety.SafetyStop(tmp_path, 0.2)
    assert not s.check("h1", 10_000) and not s.check("h2", 11_200) and not s.check("h3", 9_000)  # 19.6 %: not yet
    assert safety.SafetyStop(tmp_path, 0.2).highest == 11_200          # a restart does not forget the highest
    assert s.check("h4", 8_960)                                         # 20 % below 11,200
    stopped = json.loads((tmp_path / "stopped.json").read_text())
    assert stopped["hour"] == "h4" and stopped["highest"] == 11_200 and stopped["fall"] == pytest.approx(0.2)
    with pytest.raises(safety.RunStopped):
        safety.refuse_if_stopped(tmp_path)


def test_one_process_per_run(tmp_path):
    import os
    import subprocess
    from live import safety
    (tmp_path / "run.lock").write_text(str(os.getppid()))              # another process, alive
    with pytest.raises(RuntimeError, match="already running"):
        safety.RunLock(tmp_path).__enter__()
    dead = subprocess.run([sys.executable, "-c", "import os; print(os.getpid())"], capture_output=True, text=True)
    (tmp_path / "run.lock").write_text(dead.stdout.strip())            # a process that died: taken over
    with safety.RunLock(tmp_path):
        assert (tmp_path / "run.lock").read_text() == str(os.getpid())
    assert not (tmp_path / "run.lock").exists()


def _small_paper(tmp_path, stop_fall=None):
    folder = tmp_path / "pf"
    (folder / "strategies").mkdir(parents=True, exist_ok=True)
    doc = json.loads((V8 / "portfolio.json").read_text())
    keep = [s for s in doc["strategies"] if Path(s["config"]).name.startswith("018-05")]
    for s in keep:
        shutil.copyfile(V8 / s["config"], folder / s["config"])
    extra = {"stop_fall": stop_fall} if stop_fall else {}
    (folder / "portfolio.json").write_text(json.dumps(dict(doc, coins=["BTCUSD"], strategies=keep, **extra)))
    return folder / "portfolio.json"


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_BTCUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(600)
def test_sigterm_is_a_clean_stop(tmp_path):
    import os
    import signal
    from live.portfolio_paper import PaperRun
    clock = Clock("2025-05-20 14:20:07")
    sleeps = []

    def sleep(seconds):
        clock.sleep(seconds)
        sleeps.append(seconds)
        if len(sleeps) == 5:
            os.kill(os.getpid(), signal.SIGTERM)                        # a host's stop, during the 5th wait
    run = PaperRun(_small_paper(tmp_path), "paper", ClockedKraken(clock),
                   lambda: {"total": 10_000.0, "positions": {"BTCUSD": 0.0}}, {"BTCUSD": 0.0001},
                   clock=clock, sleep=sleep, root=tmp_path / "runs")
    try:
        run.run(max_cycles=48)
    finally:
        signal.signal(signal.SIGTERM, signal.SIG_DFL)
    assert run.stopped and 0 < run.cycles < 48
    assert "Stopped: the records closed" in (run.run_dir / "summary.md").read_text()
    assert not (run.run_dir / "run.lock").exists()


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_BTCUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(600)
def test_the_safety_stop_stops_a_paper_run_and_its_restart_is_refused(tmp_path):
    from live import safety
    from live.portfolio_paper import PaperRun
    clock = Clock("2025-05-20 14:20:07")
    totals = iter([10_000.0, 10_000.0, 10_500.0, 9_000.0, 8_300.0] + [8_000.0] * 100)   # 8,300: 21 % below 10,500
    run = PaperRun(_small_paper(tmp_path, 0.2), "paper", ClockedKraken(clock),
                   lambda: {"total": next(totals), "positions": {"BTCUSD": 0.0}}, {"BTCUSD": 0.0001},
                   clock=clock, sleep=clock.sleep, root=tmp_path / "runs")
    run.run(max_cycles=48)
    assert run.tripped is not None and run.cycles == 4 and run.stopped
    assert json.loads((run.run_dir / "stopped.json").read_text())["highest"] == 10_500.0
    assert "Stopped by the safety stop" in (run.run_dir / "summary.md").read_text()
    with pytest.raises(safety.RunStopped):
        PaperRun(_small_paper(tmp_path, 0.2), "paper", ClockedKraken(clock), lambda: {}, {"BTCUSD": 0.0001},
                 clock=clock, sleep=clock.sleep, root=tmp_path / "runs")


# ---- the cap on leverage and the fall written every hour (topic 70) ----------------------------------------------
def test_the_cap_scales_every_coin_alike_and_only_above_it():
    # account 1,000; BTC 0.02 x 100,000 = 2,000 long, ETH -1 x 1,600 = 1,600 short: leverage 3.6
    targets, prices = {"BTCUSD": 0.02, "ETHUSD": -1.0}, {"BTCUSD": 100_000.0, "ETHUSD": 1_600.0}
    capped, leverage, factor = pf.cap(targets, prices, 1_000.0, 3)
    assert leverage == pytest.approx(3.6) and factor == pytest.approx(3 / 3.6)
    assert capped["BTCUSD"] == pytest.approx(0.02 * 3 / 3.6) and capped["ETHUSD"] == pytest.approx(-3 / 3.6)
    assert sum(abs(capped[c]) * prices[c] for c in capped) == pytest.approx(3_000.0)
    same, leverage, factor = pf.cap(targets, prices, 1_000.0, 4)         # 3.6 below 4: unchanged
    assert same is targets and factor == 1.0 and leverage == pytest.approx(3.6)
    assert pf.cap(targets, prices, 1_000.0, None) == (targets, None, 1.0)  # no cap
    capped, leverage, _ = pf.cap(dict(targets, XRPUSD=50.0), prices, 1_000.0, 3)  # no price: left out of the sum
    assert leverage == pytest.approx(3.6) and capped["XRPUSD"] == pytest.approx(50 * 3 / 3.6)


@pytest.mark.skipif(not V8.exists(), reason="test portfolio missing")
@pytest.mark.parametrize("max_leverage", [0, -1, "x", True, None])
def test_a_max_leverage_not_above_0_is_refused(tmp_path, max_leverage):
    _portfolio(tmp_path, ["BTCUSD"], [])
    p = tmp_path / "portfolio.json"
    p.write_text(json.dumps({"max_leverage": max_leverage, "coins": ["BTCUSD"],
                             "strategies": [{"config": "strategies/s.json", "bar": "1d", "weight": 0.1}]}))
    with pytest.raises(pf.PortfolioError) as e:
        pf.load(p)
    assert "max_leverage" in str(e.value)


@pytest.mark.skipif(not V8.exists(), reason="test portfolio missing")
def test_max_leverage_is_read_and_absent_means_no_cap(tmp_path):
    path = _portfolio(tmp_path, ["BTCUSD"], [{"config": "strategies/s.json", "bar": "1d", "weight": 0.1}])
    p = pf.load(path)
    assert p.max_leverage is None and "max_leverage" not in p.sizing_record() and "leverage" not in p.sizing_line()
    path.write_text(json.dumps(dict(json.loads(path.read_text()), max_leverage=3)))
    p = pf.load(path)
    assert p.max_leverage == 3.0 and p.sizing_record()["max_leverage"] == 3.0 and p.sizing_line().endswith("max leverage 3")


def test_the_safety_stop_writes_the_fall_every_hour(tmp_path):
    from live import safety
    s = safety.SafetyStop(tmp_path, 0.4)
    s.check("h1", 10_000)
    assert json.loads((tmp_path / "fall.json").read_text())["fall"] == 0
    s.check("h2", 7_500)
    f = json.loads((tmp_path / "fall.json").read_text())
    assert f == {"hour": "h2", "total": 7_500.0, "highest": 10_000.0, "fall": 0.25, "stop_fall": 0.4}


# ---- live mode against a fake Kraken (live_preparation/03_live_mode.md, "How it is tested") ------------------------
class TradingKraken(ClockedKraken):
    """As Kraken for orders: market orders fill at once and move the positions; `policy(coin, hour)` may refuse
    (raise) or fill a part (returns the share filled)."""

    def __init__(self, clock, policy=None):
        super().__init__(clock)
        self.positions = {"BTCUSD": 0.0, "ETHUSD": 0.0}
        self.policy = policy or (lambda coin, hour: 1.0)
        self.sent = []

    def account(self):
        return {"total": 10_000.0, "positions": dict(self.positions)}

    def create_order(self, symbol, type, side, amount):
        coin = symbol.split("/")[0] + "USD"
        share = self.policy(coin, self.clock().floor("h"))         # may raise: a refusal
        filled = round(amount * share, 12)
        self.positions[coin] = round(self.positions[coin] + (filled if side == "buy" else -filled), 12)
        self.sent.append((coin, side, amount, filled))
        return {"id": f"o{len(self.sent)}", "filled": filled, "average": 100.0, "fee": {"cost": 0.01}}


def _three_strategies(tmp_path):
    folder = tmp_path / "pf"
    (folder / "strategies").mkdir(parents=True, exist_ok=True)
    doc = json.loads((V8 / "portfolio.json").read_text())
    keep = [s for s in doc["strategies"] if Path(s["config"]).name.startswith(("074-01", "018-05", "092-01"))]
    for s in keep:
        shutil.copyfile(V8 / s["config"], folder / s["config"])
    (folder / "portfolio.json").write_text(json.dumps(dict(doc, coins=["BTCUSD", "ETHUSD"], strategies=keep)))
    return folder / "portfolio.json"


def _live(tmp_path, policy=None, cycles=24 * 5):
    from live import kraken
    from live.portfolio_paper import PaperRun
    clock = Clock("2025-05-20 14:20:07")
    ex = TradingKraken(clock, policy)
    run = PaperRun(_three_strategies(tmp_path), "live", ex, ex.account, {"BTCUSD": 0.0001, "ETHUSD": 0.001},
                   clock=clock, sleep=clock.sleep, root=tmp_path / "runs",
                   send=lambda coin, qty: kraken.send_market_order(ex, coin, qty))
    run.run(max_cycles=cycles)
    return run, ex


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
def test_live_sends_the_orders_and_the_account_follows_the_targets(tmp_path):
    import pandas as pd
    run, ex = _live(tmp_path)
    coins = pd.read_csv(run.dir / "coins.csv")
    fills = pd.read_csv(run.dir / "fills.csv")
    sent = coins[coins["sent"]]
    assert len(sent) > 0, "no order sent: the test proves little"
    assert len(fills) == len(sent) and (fills["order"].values == sent["order"].values).all()
    assert (fills["filled"].abs().values == sent["order"].abs().values).all() and fills["error"].isna().all()
    steps = {"BTCUSD": 0.0001, "ETHUSD": 0.001}
    for c, g in coins.groupby("coin"):                # after each hour's order, the position is within half a step
        after = g["position"] + g["order"]
        assert ((g["target"] - after).abs() <= steps[c] / 2 + 1e-12).all()
    assert ex.positions == {"BTCUSD": 0.0, "ETHUSD": 0.0}          # the stop's closing orders were sent
    assert json.loads((run.dir / "session.json").read_text())["mode"] == "live"
    assert "Live run" in (run.run_dir / "summary.md").read_text()


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
def test_the_cap_acts_in_a_live_run(tmp_path):
    import pandas as pd
    from live import kraken
    from live.portfolio_paper import PaperRun
    path = _three_strategies(tmp_path)
    path.write_text(json.dumps(dict(json.loads(path.read_text()), max_leverage=0.05)))   # far below the positions held
    clock = Clock("2025-05-20 14:20:07")
    ex = TradingKraken(clock)
    run = PaperRun(path, "live", ex, ex.account, {"BTCUSD": 0.0001, "ETHUSD": 0.001}, clock=clock, sleep=clock.sleep,
                   root=tmp_path / "runs", send=lambda coin, qty: kraken.send_market_order(ex, coin, qty))
    run.run(max_cycles=24 * 5)
    coins, account = pd.read_csv(run.dir / "coins.csv"), pd.read_csv(run.dir / "account.csv")
    assert (run.dir / "cap.csv").exists(), "the cap never acted: the test proves little"
    cap = pd.read_csv(run.dir / "cap.csv")
    assert (cap.factor - 0.05 / cap.leverage_before).abs().max() < 1e-12 and (cap.factor < 1).all()
    value = (coins.target.abs() * coins.mark).groupby(coins.hour).sum()
    leverage = value / account.set_index("hour").total
    assert leverage.max() == pytest.approx(0.05)                        # never above the cap
    assert leverage[cap.hour].values == pytest.approx(0.05)             # at the cap at every hour it acted


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
def test_live_records_refused_and_partly_filled_orders_and_catches_up(tmp_path):
    import pandas as pd
    calls = {"n": 0}

    def policy(coin, hour):
        calls["n"] += 1
        if calls["n"] == 1:
            raise RuntimeError("insufficient margin")                  # the first order refused
        return 0.5 if calls["n"] == 2 else 1.0                          # the second half filled; then whole
    run, ex = _live(tmp_path, policy)
    fills = pd.read_csv(run.dir / "fills.csv")
    assert "insufficient margin" in fills["error"].iloc[0] and fills["filled"].iloc[0] == 0
    assert fills["filled"].iloc[1] == pytest.approx(abs(fills["order"].iloc[1]) * 0.5)
    coins = pd.read_csv(run.dir / "coins.csv")
    refused = fills.iloc[0]
    later = coins[(coins.coin == refused.coin) & (coins.hour > refused.hour)].iloc[0]
    assert later["order"] != 0                                         # the next hour orders the difference again
    assert ex.positions == {"BTCUSD": 0.0, "ETHUSD": 0.0}


def test_live_without_orders_on_is_refused():
    import subprocess
    r = subprocess.run([sys.executable, str(BOT / "main.py"), "run_portfolio", "--portfolio", "x.json", "--run", "y",
                        "--mode", "live"], capture_output=True, text=True, cwd=BOT)
    assert r.returncode == 2 and "--orders on" in r.stderr


# ---- stage 6's cases (live_preparation/06_live.md): records as they decide, retries after a stop, alerts, keep ----
def _cycles(run, clock, n):
    """The run loop's own steps, without its stop: launch, then n cycles on the clock."""
    from live.portfolio_paper import FIRST_TRY, HOUR
    import pandas as pd
    run.launch()
    seen = []
    for _ in range(n):
        h = pd.Timestamp(clock()).floor("h") + HOUR
        clock.sleep((h + FIRST_TRY - pd.Timestamp(clock())).total_seconds())
        run.cycle(h)
        seen.append(json.loads((run.run_dir / "alerts.json").read_text()))
    return seen


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
def test_records_are_written_as_they_decide_and_the_replay_proof_runs_during_the_run(tmp_path):
    from live.portfolio_paper import PaperRun
    from live.proof.portfolio_proof import p1_replay
    clock = Clock("2025-05-20 14:20:07")
    run = PaperRun(_three_strategies(tmp_path), "paper", ClockedKraken(clock),
                   lambda: {"total": 10_000.0, "positions": {"BTCUSD": 0.0, "ETHUSD": 0.0}},
                   {"BTCUSD": 0.0001, "ETHUSD": 0.001}, clock=clock, sleep=clock.sleep, root=tmp_path / "runs")
    _cycles(run, clock, 24 * 3)
    records = sorted((run.dir / "records").glob("*/*/record.csv"))
    assert len(records) == len(run.instances), "a record not written during the run"
    assert not list((run.dir / "records").glob("*/*/record.csv.part"))
    mid = {r: r.read_text().splitlines() for r in records}
    running = p1_replay(run.run_dir, json.loads((run.run_dir / "portfolio.json").read_text()))
    assert running and all(r["running"] and r["identical"] for r in running), [r for r in running if not r["identical"]]
    run.stop()
    final = {r: r.read_text().splitlines() for r in records}
    from live.proof.portfolio_proof import _on_our_columns
    for r in records:                       # the stop changes nothing before the last bar written during the run
        n = len(mid[r]) - 1
        a, b = _on_our_columns(mid[r], final[r])
        assert a[:n] == b[:n]
    stopped = p1_replay(run.run_dir, json.loads((run.run_dir / "portfolio.json").read_text()))
    assert all(not r["running"] and r["identical"] for r in stopped)


def _refusing(ex):
    def policy(coin, hour):
        raise RuntimeError("Kraken unavailable")
    ex.policy = policy


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
@pytest.mark.parametrize("refused", [1, 99])
def test_a_stop_closes_again_what_is_still_open_then_says_what_is_left(tmp_path, refused):
    """Kraken refuses the stop's closing orders `refused` times: once, the first retry closes everything; always, the 3
    retries (30 s apart) leave the positions open: said in summary.md and in alerts.json (broken)."""
    import pandas as pd
    from live import kraken
    from live.portfolio_paper import PaperRun, CLOSE_RETRIES, CLOSE_WAIT
    clock = Clock("2025-05-20 14:20:07")
    ex = TradingKraken(clock)
    run = PaperRun(_three_strategies(tmp_path), "live", ex, ex.account, {"BTCUSD": 0.0001, "ETHUSD": 0.001},
                   clock=clock, sleep=clock.sleep, root=tmp_path / "runs",
                   send=lambda coin, qty: kraken.send_market_order(ex, coin, qty))
    _cycles(run, clock, 24 * 5)
    held = {c: q for c, q in ex.positions.items() if q}
    assert held, "no position at the stop: the test proves little"
    left = {"n": refused}

    def policy(coin, hour):
        if left["n"] > 0:
            raise RuntimeError("Kraken unavailable")
        return 1.0
    ex.policy = policy
    real_sleep, waits = clock.sleep, []

    def sleep(s):
        waits.append(s)
        left["n"] -= 1
        real_sleep(s)
    run.sleep = sleep
    run.stop()
    alerts = json.loads((run.run_dir / "alerts.json").read_text())
    summary = (run.run_dir / "summary.md").read_text()
    if refused == 1:
        assert waits == [CLOSE_WAIT] and ex.positions == {"BTCUSD": 0.0, "ETHUSD": 0.0}
        assert alerts["broken"] == [] and "Not flat" not in summary
    else:
        assert waits == [CLOSE_WAIT] * CLOSE_RETRIES and ex.positions == {**{"BTCUSD": 0.0, "ETHUSD": 0.0}, **held}
        assert alerts["broken"] == ["not flat after the stop: " + ", ".join(f"{c} {q:g}" for c, q in sorted(held.items()))]
        assert "**Not flat after the stop** (3 retries)" in summary
    fills = pd.read_csv(run.dir / "fills.csv")
    assert (fills["error"].fillna("") == "RuntimeError: Kraken unavailable").sum() == len(held) * min(refused, 1 + CLOSE_RETRIES)
    assert "stopped_utc" in json.loads((run.dir / "session.json").read_text())


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
def test_positions_off_target_two_hours_in_a_row_are_broken_and_the_cap_is_high_exposure(tmp_path):
    from live import kraken
    from live.portfolio_paper import PaperRun, OFF_TARGET_HOURS
    path = _three_strategies(tmp_path)
    clock = Clock("2025-05-20 14:20:07")
    ex = TradingKraken(clock)
    _refusing(ex)                                                   # every order refused: the account stays flat
    run = PaperRun(path, "live", ex, ex.account, {"BTCUSD": 0.0001, "ETHUSD": 0.001}, clock=clock,
                   sleep=clock.sleep, root=tmp_path / "runs", send=lambda coin, qty: kraken.send_market_order(ex, coin, qty))
    seen = _cycles(run, clock, 24 * 5)
    gaps = [sum(abs(t) * run.marks[c] for c, (t, _, _) in run.last_orders.items())]
    assert gaps[0] > 0.10 * 10_000, "the targets never reach 10 % of the account: the test proves little"
    off = [i for i, a in enumerate(seen) if any(r.startswith("positions off target") for r in a["broken"])]
    assert off, "never broken"
    first = off[0]                         # the hour before it was off target once only: not yet broken
    assert not any(r.startswith("positions off target") for r in seen[first - 1]["broken"])
    assert all(a["high_exposure"] == [] for a in seen)               # no cap in this portfolio
    # the cap: the same run with a cap far below the positions; orders filled
    path.write_text(json.dumps(dict(json.loads(path.read_text()), max_leverage=0.05)))
    clock = Clock("2025-05-20 14:20:07")
    ex = TradingKraken(clock)
    run = PaperRun(path, "live", ex, ex.account, {"BTCUSD": 0.0001, "ETHUSD": 0.001}, clock=clock, sleep=clock.sleep,
                   root=tmp_path / "runs2", send=lambda coin, qty: kraken.send_market_order(ex, coin, qty))
    seen = _cycles(run, clock, 24 * 5)
    import pandas as pd
    capped = set(pd.read_csv(run.dir / "cap.csv")["hour"].astype(str))
    flagged = {a["hour"] for a in seen if a["high_exposure"]}
    assert capped and flagged == capped
    assert all(a["broken"] == [] for a in seen)                      # orders filled: never off target


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
def test_stop_and_keep_then_a_changed_portfolio_trades_only_the_difference(tmp_path):
    """06_live.md, cases 1 to 3: a live run marked keep_positions stops without closing; a new run with another size and
    without ETHUSD starts on the held positions: its first cycle's orders are target - held, ETHUSD closed, nothing
    else sent."""
    import pandas as pd
    from live import kraken, portfolio as pf
    from live.portfolio_paper import PaperRun, KEEP
    steps = {"BTCUSD": 0.0001, "ETHUSD": 0.001}
    clock = Clock("2025-05-20 14:20:07")
    ex = TradingKraken(clock)
    send = lambda coin, qty: kraken.send_market_order(ex, coin, qty)
    run = PaperRun(_three_strategies(tmp_path), "live", ex, ex.account, steps, clock=clock, sleep=clock.sleep,
                   root=tmp_path / "runs", send=send)
    _cycles(run, clock, 24 * 5)
    held = dict(ex.positions)
    assert held["BTCUSD"] and held["ETHUSD"], "no position on a coin: the test proves little"
    (run.run_dir / KEEP).touch()
    sent = len(ex.sent)
    run.stop()
    assert ex.positions == held and len(ex.sent) == sent                 # nothing sent, nothing closed
    assert not (run.run_dir / KEEP).exists()
    assert "positions kept" in (run.run_dir / "summary.md").read_text()
    last = pd.read_csv(run.dir / "coins.csv").groupby("coin").tail(1)
    assert not last["sent"].any() and (last["target"] == 0).all()        # the stop's orders recorded, not sent
    assert json.loads((run.run_dir / "alerts.json").read_text())["broken"] == []
    # the change: another size, ETHUSD left out; a new run on the account as it is
    path = _three_strategies(tmp_path)
    doc = json.loads(path.read_text())
    path.write_text(json.dumps(dict(doc, coins=["BTCUSD"], size=0.5)))
    clock.sleep(3600)
    run2 = PaperRun(path, "live2", ex, ex.account, steps, clock=clock, sleep=clock.sleep, root=tmp_path / "runs",
                    send=send)
    sent = len(ex.sent)
    _cycles(run2, clock, 1)
    first = pd.read_csv(run2.dir / "coins.csv").set_index("coin")
    assert set(first.index) == {"BTCUSD", "ETHUSD"}
    for c in first.index:
        assert first.loc[c, "position"] == pytest.approx(held[c])          # it started on the held positions
        assert first.loc[c, "order"] == pf.order(first.loc[c, "target"], held[c], steps[c])
    assert first.loc["ETHUSD", "target"] == 0 and first.loc["ETHUSD", "order"] == -held["ETHUSD"]
    assert len(ex.sent) - sent == int((first["order"] != 0).sum())       # only those orders sent
    assert ex.positions["ETHUSD"] == 0.0


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_BTCUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
def test_a_mark_left_by_a_stop_during_the_warm_up_is_not_carried_over(tmp_path):
    from live.portfolio_paper import PaperRun, KEEP
    clock = Clock("2025-05-20 14:20:07")
    run = PaperRun(_small_paper(tmp_path), "paper", ClockedKraken(clock),
                   lambda: {"total": 10_000.0, "positions": {"BTCUSD": 0.0}}, {"BTCUSD": 0.0001},
                   clock=clock, sleep=clock.sleep, root=tmp_path / "runs")
    run.run_dir.mkdir(parents=True, exist_ok=True)
    (run.run_dir / KEEP).touch()
    run.launch()
    assert not (run.run_dir / KEEP).exists()


# ---- the daily replay proof (live_preparation/06_live.md): a decision changed by hand is broken ---------------------
@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
def test_the_daily_replay_proof_alerts_a_changed_decision_and_keeps_it(tmp_path):
    from live.portfolio_paper import PaperRun
    from live.proof import daily
    clock = Clock("2025-05-20 14:20:07")
    run = PaperRun(_three_strategies(tmp_path), "paper", ClockedKraken(clock),
                   lambda: {"total": 10_000.0, "positions": {"BTCUSD": 0.0, "ETHUSD": 0.0}},
                   {"BTCUSD": 0.0001, "ETHUSD": 0.001}, clock=clock, sleep=clock.sleep, root=tmp_path / "runs")
    _cycles(run, clock, 24 * 3)
    before = {p: p.read_bytes() for p in run.run_dir.rglob("*") if p.is_file()}
    assert daily.main(run.run_dir)                                     # running, unchanged: identical, no alert
    first = json.loads((run.run_dir / "alerts_proof.json").read_text())
    assert first["broken"] == [] and first["sessions"] == ["session_01"] and first["identical"] == first["records"] == 6
    assert first["max_age_min"] == 1500
    after = {p: p.read_bytes() for p in run.run_dir.rglob("*") if p.is_file() and p.name != "alerts_proof.json"}
    assert after == before                                             # it changes no file of the run
    run.stop()
    rec = sorted((run.dir / "records").glob("092-01*/ETHUSD/record.csv"))[0]
    lines = rec.read_text().splitlines()
    head = lines[0].split(",")
    row = lines[3].split(",")
    i = head.index("forecast")
    row[i] = str(float(row[i] or 0) + 1.0)                             # one decision changed by hand
    rec.write_text("\n".join(lines[:3] + [",".join(row)] + lines[4:]) + "\n")
    assert not daily.main(run.run_dir)                                 # stopped since the last check: proven again
    second = json.loads((run.run_dir / "alerts_proof.json").read_text())
    assert second["broken"] == [f"replay: session_01 {rec.parent.parent.name} ETHUSD differs from the engine"]
    assert second["identical"] == 5 and second["records"] == 6
    assert not daily.main(run.run_dir)                                 # nothing changed since: the difference stays
    third = json.loads((run.run_dir / "alerts_proof.json").read_text())
    assert third["broken"] == second["broken"] and third["sessions"] == ["session_01"]
    rec.write_text("\n".join(lines) + "\n")                            # put back: identical again, the alert ends
    assert daily.main(run.run_dir)
    fourth = json.loads((run.run_dir / "alerts_proof.json").read_text())
    assert fourth["broken"] == []
    assert daily.main(run.run_dir)                                     # a stopped session already proven: not again
    assert json.loads((run.run_dir / "alerts_proof.json").read_text())["sessions"] == []


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
def test_a_daily_replay_proof_that_cannot_run_is_broken(tmp_path):
    from live.portfolio_paper import PaperRun
    from live.proof import daily
    clock = Clock("2025-05-20 14:20:07")
    run = PaperRun(_small_paper(tmp_path), "paper", ClockedKraken(clock),
                   lambda: {"total": 10_000.0, "positions": {"BTCUSD": 0.0}}, {"BTCUSD": 0.0001},
                   clock=clock, sleep=clock.sleep, root=tmp_path / "runs")
    _cycles(run, clock, 24)
    (run.dir / "candles" / "BTCUSD.csv").unlink()                      # a session that cannot be read
    assert not daily.main(run.run_dir)
    doc = json.loads((run.run_dir / "alerts_proof.json").read_text())
    assert len(doc["broken"]) == 1 and doc["broken"][0].startswith("replay proof failed to run: FileNotFoundError")
    assert doc["error"] == doc["broken"][0] and doc["max_age_min"] == 1500


def test_a_running_record_is_compared_on_the_columns_both_have():
    """Found live (2026-12-10): the engine's end closes the position, and the closing lays a diagnostic column out
    differently (one column where a running record has sub-columns); on a running session a column only one record
    has is not compared, but the decision columns must be in both, and a different value is found. The balance
    columns are never compared."""
    from live.proof.portfolio_proof import _on_our_columns
    head = "timestamp,close,forecast,postRebalance_current_allocation,postRebalance_total_value"
    ours = [head + ",dbg.controls.passed,balances.USDT.free", "d1,10,0.5,0.2,1000,True,900", "d2,11,0.4,0.2,1001,True,800"]
    theirs = [head + ",dbg,balances.USDT.free", "d1,10,0.5,0.2,1000,{},1000", "d2,11,0.4,0.2,1001,x,1000"]
    a, b = _on_our_columns(ours, theirs)
    assert a == b == [head, "d1,10,0.5,0.2,1000", "d2,11,0.4,0.2,1001"]
    a, b = _on_our_columns(ours, [theirs[0], "d1,10,0.5,0.3,1000,{},1000", theirs[2]])
    assert a != b                                                     # a decision differs: found
    no_forecast = "timestamp,close,postRebalance_current_allocation,postRebalance_total_value,dbg"
    a, b = _on_our_columns(ours, [no_forecast, "d1,10,0.2,1000,{}", "d2,11,0.2,1001,x"])
    assert a[0] != b[0] and "<absent>" in b[0]                        # a decision column missing: found


# ---- Kraken's minimum order value (live_preparation/06_live.md, found live 2026-12-18) -----------------------------
def test_an_order_worth_less_than_the_minimum_is_no_order():
    from live import kraken
    assert kraken.MIN_ORDER_VALUE == 0.01
    shib = 3.153e-06                                                   # SHIBUSD's price on 2026-12-18, step 1,000
    assert pf.order(-476754, -475000, 1000) == -2000                   # without a price: as before
    assert pf.order(-476754, -475000, 1000, shib, 0.01) == 0.0         # 0.0063 USD: refused by Kraken, not sent
    assert pf.order(-480000, -475000, 1000, shib, 0.01) == -5000       # 0.0158 USD: sent
    assert pf.order(0.0102, 0.0, 0.0001, 100_000.0, 0.01) == 0.0102    # far above: unchanged


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
def test_live_sends_no_order_worth_less_than_the_minimum(tmp_path, monkeypatch):
    """A minimum far above the test's small orders (40 USD), so it acts often: no order below it is sent, none is
    refused, the targets are still recorded; at the stop, what no order can close does not count as left open."""
    import pandas as pd
    from live import kraken
    from live.portfolio_paper import PaperRun
    monkeypatch.setattr(kraken, "MIN_ORDER_VALUE", 40.0)
    clock = Clock("2025-05-20 14:20:07")
    ex = TradingKraken(clock)
    run = PaperRun(_three_strategies(tmp_path), "live", ex, ex.account, {"BTCUSD": 0.0001, "ETHUSD": 0.001},
                   clock=clock, sleep=clock.sleep, root=tmp_path / "runs",
                   send=lambda coin, qty: kraken.send_market_order(ex, coin, qty))
    run.run(max_cycles=24 * 5)
    coins = pd.read_csv(run.dir / "coins.csv")
    fills = pd.read_csv(run.dir / "fills.csv")
    assert (fills["order"].abs() * coins.set_index(["hour", "coin"]).loc[list(zip(fills["hour"], fills["coin"])), "mark"]
            .values >= 40.0).all()                                       # every order sent is worth 40 USD or more
    small = coins[(coins["order"] == 0) & ((coins["target"] - coins["position"]).abs() * coins["mark"].fillna(0) > 0)]
    assert len(small) > 0, "the minimum never acted: the test proves little"
    assert fills["error"].isna().all() and not any(run.unfilled.values())
    assert run.left_open == {}                                          # leftovers under 40 USD: not "not flat"


@pytest.mark.skipif(not V8.exists() or not (BOT / "local_data" / "kraken_ETHUSD_1h.csv").exists(),
                    reason="test portfolio or data missing")
@pytest.mark.timeout(900)
def test_mock_fills_no_order_worth_less_than_the_minimum(tmp_path, monkeypatch):
    """Mock is the rehearsal against Kraken: Kraken's minimum applies there too (the operator, 2026-12-18); a minimum
    far above the test's orders (40 USD) so it acts: no order under it filled; the targets still recorded."""
    import pandas as pd
    from live import kraken
    from live.portfolio_run import run_mock_mode
    monkeypatch.setattr(kraken, "MIN_ORDER_VALUE", 40.0)
    folder = tmp_path / "pf"
    (folder / "strategies").mkdir(parents=True)
    doc = json.loads((V8 / "portfolio.json").read_text())
    keep = [s for s in doc["strategies"] if Path(s["config"]).name.startswith(("074-01", "018-05"))]
    for s in keep:
        shutil.copyfile(V8 / s["config"], folder / s["config"])
    (folder / "portfolio.json").write_text(json.dumps(dict(doc, coins=["BTCUSD", "ETHUSD"], strategies=keep)))
    run = run_mock_mode(folder / "portfolio.json", "mock", 20, 10_000, {"BTCUSD": 0.0001, "ETHUSD": 0.001},
                        FakeKraken(), now=pd.Timestamp("2025-06-10 13:27:11"), root=tmp_path / "runs")
    coins = pd.read_csv(run / "session_01" / "coins.csv")
    filled = coins[coins["order"] != 0]
    assert len(filled) > 0 and (filled["order"].abs() * filled["price"] >= 40.0 * 0.99).all()   # price: with slippage
    held_back = coins[(coins["order"] == 0) & (coins["gap_left"].abs() > 0)]
    assert len(held_back) > 0, "the minimum never acted: the test proves little"
