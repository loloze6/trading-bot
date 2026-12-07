"""Stage 4 (04_hosting.md): measure a full-size paper run on a simulated clock: v8's 15 strategies on 21 coins (315 instances).
Reports launch time, per-cycle time, peak memory, disk of the run folder. Read-only on the repo."""
import json, shutil, sys, time, resource, datetime
from pathlib import Path
import pandas as pd
BOT = Path("/home/user/trading-bot/trading-bot"); sys.path.insert(0, str(BOT))
from live.portfolio_paper import PaperRun
OUT = Path(sys.argv[1]); CYCLES = int(sys.argv[2])
COINS = "AAVE ADA AVAX BTC DOGE ETH INJ LTC NEAR SUI TRX XMR XRP ZEC XLM SOL DASH UNI LINK FET SHIB".split()
V8 = BOT / "portfolios/v8_12coins"
folder = OUT / "pf"; shutil.rmtree(OUT, ignore_errors=True); (folder / "strategies").mkdir(parents=True)
doc = json.loads((V8 / "portfolio.json").read_text())
for s in doc["strategies"]: shutil.copyfile(V8 / s["config"], folder / s["config"])
(folder / "portfolio.json").write_text(json.dumps(dict(doc, coins=[c + "USD" for c in COINS])))
class Clock:
    def __init__(self, t): self.t = pd.Timestamp(t)
    def __call__(self): return self.t
    def sleep(self, s): self.t += datetime.timedelta(seconds=s)
class K:
    def __init__(self, clock):
        self.clock = clock; self.df = {}
        for c in COINS:
            d = pd.read_csv(BOT / f"local_data/kraken_{c}USD_1h.csv", usecols=["timestamp","open","high","low","close","volume"], parse_dates=["timestamp"])
            d["ms"] = d["timestamp"].astype("int64") // 1_000_000; self.df[f"{c}/USD:USD"] = d
    def fetch_ohlcv(self, symbol, timeframe, since=None, limit=2000):
        now_ms = int(self.clock().value // 1_000_000); d = self.df[symbol]
        r = d[(d["ms"] >= since - since % 3_600_000) & (d["ms"] <= now_ms)].head(limit)
        return r[["ms","open","high","low","close","volume"]].values.tolist()
clock = Clock(sys.argv[3] if len(sys.argv) > 3 else "2025-10-01 14:20:07")
ex = K(clock)
wall = time.time; times = []
t0 = wall()
run = PaperRun(folder / "portfolio.json", "measure", ex, lambda: {"total": 10_000.0, "positions": {c + "USD": 0.0 for c in COINS}},
               {c + "USD": 0.0001 for c in COINS}, clock=clock, sleep=clock.sleep, root=OUT / "runs")
t_launch = wall() - t0
orig = run._feed
def timed(h):
    a = wall(); orig(h); times.append(wall() - a)
run._feed = timed
t1 = wall(); run.run(max_cycles=CYCLES); t_cycles = wall() - t1
size = sum(p.stat().st_size for p in (OUT / "runs").rglob("*") if p.is_file())
cand = sum(p.stat().st_size for p in (OUT / "runs").rglob("candles/*") if p.is_file())
print(json.dumps({"instances": len(doc["strategies"]) * len(COINS), "launch_s": round(t_launch, 1),
  "cycles": CYCLES, "cycles_total_s": round(t_cycles, 1), "feed_s_median": round(sorted(times)[len(times)//2], 2),
  "feed_s_max": round(max(times), 2), "peak_rss_MB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024,
  "run_folder_MB": round(size / 1e6, 1), "of_which_candles_MB": round(cand / 1e6, 1)}, indent=1))
