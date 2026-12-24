"""Dig 7, falls: the bot's daily fall strategies DECIDING AT ANOTHER HOUR, by the bot's own engine, unchanged.   VENV_PYTHON falls/clock.py data HOUR | run HOUR [N]   -> ~/falls_clock/<HOUR>/<strategy>.pkl (positions by day and coin; outside git)
How: private copies of the code outside git (~/clock_<HOUR>, as scales/midnight.py; shared code untouched), whose price folder holds the joined hourly prices (Kraken spot, then Kraken Futures' own) made into 24-hour days that close at HOUR UTC. A strategy then "decides at the hour with the last 24 hours in place of the day": every rule that says yesterday, 5 days, 20 days counts days of that clock.
ONE LONG RUN a coin in place of the 4-month windows: these strategies learn nothing from a window (their configs hold fixed numbers). Proof asked before use: at HOUR 0 the positions must be the record's (bot_by_strategy, held / its weight).
Why this can't leak: a day of any clock is used from its close; finished plans; nothing after 2026-08-31 is in the folder."""
import json, os, re, sys, shutil, subprocess, tempfile, time, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[5]; STEPS = HERE.parents[3]; HR = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 0; REP = Path.home() / f"clock_{HR:02d}"; RS = REP / "strategy_designer_v2/steps_cards"; OUT = Path.home() / f"falls_clock/{HR:02d}"
W_ = ("weekend", "saturday", "sunday", "thursday", "midweek", "friday", "monday", "week-"); B_ = ("rebound", "bounce", "fall", "drop", "low-close", "reversal", "fade", "steep")
def family():
    j = json.loads((HERE.parent / "bot_held_by_window.json").read_text()); o = {}
    for s, n in j["names"].items():
        l = n.split("_")[-2]
        if n.endswith("_1d") and any(x in l for x in B_) and not any(x in l for x in W_): run, i = n.split("_run__"); o[s] = STEPS / f"03_test_plan/{run}_run/plans/{i}_config.json"
    if os.environ.get("HELD4"): o = {s: p for s, p in o.items() if sum(s in w["weights"] for w in j["windows"].values()) >= 4}
    return o, j
def data():
    if not REP.exists(): shutil.copytree(Path.home() / "replica_clock", REP)
    import yaml; sys.path.insert(0, str(HERE.parent)); import fast; d = REP / "trading-bot/local_data"; d.mkdir(exist_ok=True); cov = {}
    for c in fast.COINS:
        f = ROOT / f"trading-bot/local_data/joined/kraken_{c}USD_1h.csv"
        if not f.exists(): print("no hours", c); continue
        h = pd.read_csv(f); cols = list(h.columns); h.index = pd.to_datetime(h.timestamp); h = h[~h.index.duplicated()][:"2026-08-31 23:59"]; a = {k: "sum" for k in cols if k not in ("timestamp", "close_time")} | {"open": "first", "high": "max", "low": "min", "close": "last"}; x = h.apply(lambda s: pd.to_numeric(s, errors="coerce") if s.name not in ("timestamp", "close_time") else s).resample("24h", offset=f"{HR}h").agg(a).dropna(subset=["close"]); x = x[x.index + pd.Timedelta("24h") <= pd.Timestamp("2026-09-01")]
        g = f.with_name(f"kraken_{c}USD_1d.csv")     # days older than the first hour: the file's own midnight days, for the warm-up only
        if g.exists(): y = pd.read_csv(g); y.index = pd.to_datetime(y.timestamp.astype(str).str[:10]); y = y[y.index < x.index[0].normalize()]; x = pd.concat([y.reindex(columns=x.columns), x]) if len(y) else x
        if "number_of_trades" in x: x["number_of_trades"] = x.number_of_trades.astype(int)
        x["timestamp"] = x.index.strftime("%Y-%m-%d"); x["close_time"] = x.timestamp + " 23:59:59.999"; x[[k for k in (cols if "close_time" in cols else cols)]].to_csv(d / f"kraken_{c}USD_1d.csv", index=False); cov[f"kraken_{c}USD_1d.csv"] = [{"start": None, "end": "2026-08-31", "source": "Kraken joined hours, for this check", "recorded": "2026-12-24"}]
    (d / "coverage.yaml").write_text(yaml.safe_dump({"files": cov})); print(HR, len(cov), "coins")
def engine():
    os.environ["PRICE_SERIES"] = "spot"; sys.path[:0] = [str(RS / p) for p in ("orchestration/common_record/helper", "../../live_preparation/coin_choice/helper", "common")]; import common_record as cr, backtest as bt; assert str(REP) in cr.__file__ and str(REP) in str(cr.coins.DATA) and str(REP) in str(cr.rb.BT); return cr, bt
def run(limit=None, coins=None):
    cr, bt = engine(); F, _ = family(); OUT.mkdir(parents=True, exist_ok=True); W = json.loads(cr.WINDOWS.read_text()); cs = coins or sorted(p.name.split("_")[1][:-3] for p in (REP / "trading-bot/local_data").glob("kraken_*USD_1d.csv")); todo = [(s, p) for s, p in F.items() if not (OUT / f"{s}.pkl").exists()][:limit]
    for s, cfg in todo:
        t = time.time(); dest = Path.home() / f"falls_raw/{HR:02d}/{s}"; shutil.rmtree(dest, ignore_errors=True); dest.mkdir(parents=True); (dest / "config.json").write_bytes(cfg.read_bytes()); wu = cr.coins.plan_warmup(sys.executable, cfg, "1d")
        def call(c):
            x = pd.read_csv(REP / f"trading-bot/local_data/kraken_{c}USD_1d.csv", usecols=["timestamp"]).timestamp; a = max(pd.Timestamp("2018-09-01"), pd.Timestamp(x.iloc[0]) + max(pd.Timedelta("90D"), pd.Timedelta(wu)) + pd.Timedelta("5D")); w = json.loads(json.dumps(W[0])); w["test"] = {"start": str(a.date()), "end": "2026-08-30"}
            go = lambda: cr.rb.run_part(sys.executable, cfg, cr.rb.protocol(sys.executable, f"{c}USD", "1d", None, [w], [f"{x}USD" for x in cs]), [1], dest / f"{c}USD", dest / f"{c}USD" / "windows"); ok, bad = go(); q = re.search(r"required_bars=(\d+)", str(bad))
            if bad and q: b = max(a, pd.Timestamp(x.iloc[0][:10]) + pd.Timedelta(days=int(q.group(1)) + 5)); w["test"]["start"] = str(b.date()); ok, bad = go() if b < pd.Timestamp("2026-08-01") else (ok, bad)     # a coin too young: from the day it is warm
            return c, len(ok), [str(b)[-300:] for b in bad]
        with ThreadPoolExecutor(int(os.environ.get("PAR", 4))) as ex: R = list(ex.map(call, cs))
        bad = [r for r in R if r[2]]
        if len(bad) < len(R): subprocess.run([sys.executable, str(RS / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True); d = pd.read_csv(dest / "chart_bars.csv.gz", usecols=["coin", "timestamp", "close", "position"]); d["day"] = pd.to_datetime(d.timestamp.str[:10] if d.timestamp.dtype == object else d.timestamp); d.pivot_table(index="day", columns="coin", values="position").rename(columns=lambda c: c[:-3]).to_pickle(OUT / f"{s}.pkl")
        print(HR, s, "coins", len(R) - len(bad), f"{time.time() - t:.0f} s", bad[:1], flush=True); shutil.rmtree(dest, ignore_errors=True)
if __name__ == "__main__": {"data": data, "run": lambda: run(int(sys.argv[3]) if len(sys.argv) > 3 else None)}[sys.argv[1]]()
