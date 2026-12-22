"""The restart of 2026-12-21, rebuilt off the host (read-only on the repo): v8_24coins on Kraken's real hourly candles,
the bot's own PaperRun on a simulated clock, launched at the live sessions' exact times:
  s1 = session_01 (launched 2026-12-09 15:50:58) run on WITHOUT the stop, to END;
  s2 = session_02 (launched 2026-12-21 13:59:26) to END.
Every cycle, per record (strategy, coin): units, scale (USD position = scale x units x close), the forecast target
(sizing_target_allocation) and the allocation held, written to OUT/<name>_records.csv; per coin, target and mark.
The account is fixed (538.0 USD; no order sent): the records decide on their own books, so their decisions do not
depend on it (the scales do, slightly). The first run fetches the candles into OUT/candles, the second reads them:
not both at once on an empty OUT. Results: restart_result.json, read in 06_live.md (run log, 2026-12-22).
Usage: python restart_repro.py OUT END s1|s2"""
import sys, os, json, datetime
from pathlib import Path
import pandas as pd
OUT = Path(sys.argv[1]).resolve(); END = pd.Timestamp(sys.argv[2]); WHICH = sys.argv[3]
BOT = Path(__file__).resolve().parents[2] / "trading-bot"; sys.path.insert(0, str(BOT)); os.chdir(BOT)
from live import kraken, portfolio as pf
from live.portfolio_paper import PaperRun, FIRST_TRY, HOUR
OUT.mkdir(parents=True, exist_ok=True)
P = "portfolios/v8_24coins/portfolio.json"; p = pf.load(P)
cache = OUT / "candles"; cache.mkdir(exist_ok=True)
ex = kraken.make_exchange("real", with_keys=False)
steps = kraken.instrument_steps(p.coins, ex)
data = {}
for c in p.coins:
    f = cache / f"{c}.csv"
    if not f.exists():
        rows = kraken.fetch_completed_candles(ex, c, 3600, pd.Timestamp("2023-06-01"), END)
        rows.to_csv(f, index=False, date_format="%Y-%m-%d %H:%M:%S")
    d = pd.read_csv(f, parse_dates=["timestamp"]); d["ms"] = d["timestamp"].astype("int64") // 1_000_000
    data[kraken.ccxt_symbol(c)] = d
class Clock:
    def __init__(self, t): self.t = pd.Timestamp(t)
    def __call__(self): return self.t
    def sleep(self, s): self.t += datetime.timedelta(seconds=s)
class Ex:
    def __init__(self, clock): self.clock = clock
    def fetch_ohlcv(self, symbol, timeframe, since=None, limit=2000, params=None):
        now_ms = int(self.clock().value // 1_000_000); d = data[symbol]
        r = d[(d["ms"] >= since - since % 3_600_000) & (d["ms"] <= now_ms)].head(limit)
        return r[["ms", "open", "high", "low", "close", "volume"]].values.tolist()
start = {"s1": "2026-12-09 15:50:58.987", "s2": "2026-12-21 13:59:26.333"}[WHICH]
clock = Clock(start)
PaperRun._write_records = lambda self: None   # the records are read from memory here, not written
run = PaperRun(P, WHICH, Ex(clock), lambda: {"total": 538.0, "positions": {c: 0.0 for c in p.coins}}, steps,
               clock=clock, sleep=clock.sleep, root=OUT / "runs")
run.launch()
rows = []
while True:
    h = pd.Timestamp(clock()).floor("h") + HOUR
    if h > END: break
    clock.sleep((h + FIRST_TRY - pd.Timestamp(clock())).total_seconds())
    run.cycle(h)
    for u in run.instances:
        st = u.inst.parts["portfolio_state_tracker"].states
        last = st[-1] if st else {}
        rows.append({"hour": h, "strategy": u.strategy.name, "coin": u.coin, "units": u.units,
                     "scale": run.scales.get(id(u)), "mark": run.marks.get(u.coin),
                     "forecast_target": last.get("sizing_target_allocation"),
                     "held_allocation": last.get("postRebalance_current_allocation"),
                     "bar": str(last.get("timestamp"))})
pd.DataFrame(rows).to_csv(OUT / f"{WHICH}_records.csv", index=False)
print("done", WHICH, len(rows))
