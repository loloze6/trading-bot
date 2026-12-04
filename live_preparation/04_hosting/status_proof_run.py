"""Stage 4 build proof (04_hosting.md, "Build"): a short paper run of portfolios/v8_21coins (315 instances) on a
simulated clock with the local hourly files, written where `status.sh` reads (OUT/live_runs/NAME/), so `status.sh` and
`healthcheck.sh` can be tried off the host. Adapted from measure_paper.py; the portfolio is the real folder, unchanged.

    VENV/bin/python live_preparation/04_hosting/status_proof_run.py OUT NAME CYCLES ["2025-10-01 14:20:07"]
"""
import datetime
import json
import shutil
import sys
from pathlib import Path

import pandas as pd

BOT = Path(__file__).resolve().parents[2] / "trading-bot"
sys.path.insert(0, str(BOT))
from live.portfolio_paper import PaperRun  # noqa: E402
from live import portfolio as pf  # noqa: E402

OUT, NAME, CYCLES = Path(sys.argv[1]), sys.argv[2], int(sys.argv[3])
START = sys.argv[4] if len(sys.argv) > 4 else "2025-10-01 14:20:07"
PORTFOLIO = BOT / "portfolios" / "v8_21coins" / "portfolio.json"
COINS = pf.load(PORTFOLIO).coins


class Clock:
    def __init__(self, t): self.t = pd.Timestamp(t)
    def __call__(self): return self.t
    def sleep(self, s): self.t += datetime.timedelta(seconds=s)


class K:
    """Kraken's fetch_ohlcv answered from local_data/kraken_<COIN>_1h.csv, as at the clock's time."""
    def __init__(self, clock):
        self.clock, self.df = clock, {}
        for c in COINS:
            d = pd.read_csv(BOT / "local_data" / f"kraken_{c}_1h.csv",
                            usecols=["timestamp", "open", "high", "low", "close", "volume"], parse_dates=["timestamp"])
            d["ms"] = d["timestamp"].astype("int64") // 1_000_000
            self.df[f"{c[:-3]}/USD:USD"] = d

    def fetch_ohlcv(self, symbol, timeframe, since=None, limit=2000):
        now_ms = int(self.clock().value // 1_000_000)
        d = self.df[symbol]
        r = d[(d["ms"] >= since - since % 3_600_000) & (d["ms"] <= now_ms)].head(limit)
        return r[["ms", "open", "high", "low", "close", "volume"]].values.tolist()


shutil.rmtree(OUT, ignore_errors=True)
clock = Clock(START)
run = PaperRun(PORTFOLIO, NAME, K(clock), lambda: {"total": 100.0, "positions": {c: 0.0 for c in COINS}},
               {c: 0.0001 for c in COINS}, clock=clock, sleep=clock.sleep, root=OUT / "live_runs")
run.run(max_cycles=CYCLES)
info = json.loads((run.dir / "session.json").read_text())
print(json.dumps({"instances": info["instances"], "run_dir": str(run.run_dir), "cycles": run.cycles}))
