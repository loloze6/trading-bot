"""The bot's daily strategies on 26 funds that are not coins, 2005 to 2024 (RUN.md, rules written before).   python = /root/venv/bin/python -W ignore
  elsewhere/run.py fetch | data | run [N]     -> /root/elsewhere/raw.pkl | the engine's price folder and prices.pkl | days/<Z or Y>_<strategy>.csv.gz
Two names a market in the engine's folder: Z<fund> as it is, Y<fund> with the coins' swing. Days are the made-up calendar's: day n from 2005-01-01 is the n-th trading day of New York since the first bar.
Why this can't leak: nothing after 2024-12-31 is asked for (asserted); a bar holds its own day; the scale of Y uses the 250 days before; the engine sees a market's bars in their order."""
import json, os, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
os.environ.setdefault("STUDY_CACHE", "/root/study_cache"); HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "scales")]; import bot_at_the_time as B
D = Path("/root/elsewhere"); D.mkdir(exist_ok=True); OUT = D / "days"; OUT.mkdir(exist_ok=True); RAW, PX = D / "raw.pkl", D / "prices.pkl"; T0 = pd.Timestamp("2005-01-01"); END = "2024-12-31"; name = B.name
M11 = "GLD SLV CPER USO BNO UNG SPY QQQ FXE FXB FXF".split(); M15 = "IWM EWJ EWG EWU EWZ FXI EWY EWA PPLT PALL CORN WEAT SOYB UGA DBB".split(); ALL = M11 + M15
OURS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE 1000PEPE".split()
def fetch():
    def one(s):
        u = f"https://query2.finance.yahoo.com/v8/finance/chart/{s}?period1=915148800&period2=1735689600&interval=1d&events=div"       # 1999-01-01 to 2025-01-01 00:00 UTC, the end not included
        for i in range(6):
            r = subprocess.run(["curl", "-s", "-m", "60", "-A", "Mozilla/5.0 research-client", u], capture_output=True, text=True).stdout
            try: q = json.loads(r)["chart"]["result"][0]; q.pop("meta"); break
            except Exception: time.sleep(8 * (i + 1))
        else: return None
        x = q["indicators"]["quote"][0]; d = pd.DataFrame({k: x[k] for k in ("open", "high", "low", "close", "volume")} | {"adj": q["indicators"]["adjclose"][0]["adjclose"]}, index=pd.to_datetime(q["timestamp"], unit="s").normalize()); assert d.index.max() <= pd.Timestamp(END), s; return d[~d.index.duplicated()]
    R = {}
    for s in ALL + ["%5EIRX"]: R[s] = one(s); print(s, "NOT FETCHED" if R[s] is None else (len(R[s]), str(R[s].index[0].date()), str(R[s].index[-1].date()), "rows without a close", int(R[s].close.isna().sum())), flush=True); time.sleep(.5)
    pd.to_pickle(R, RAW)
def data():
    """Real bars on New York's days -> two files a market in the engine's folder."""
    R = pd.read_pickle(RAW); cal = R["SPY"].dropna(subset=["close"]).index; cal = cal[cal <= END]; fake = pd.DatetimeIndex(T0 + pd.to_timedelta(np.arange(len(cal)), unit="D")); assert fake[-1] < pd.Timestamp("2025-01-01")
    ret = pd.DataFrame({c: pd.read_csv(B.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"], parse_dates=["timestamp"]).set_index("timestamp").close.pct_change() for c in OURS})["2022":"2024"]; S = float(ret.std().median()); note = {"S, the coins' daily swing": round(S, 4)}; P = {}
    import yaml; cov = yaml.safe_load((B.DATA / "coverage.yaml").read_text())
    for s in ALL:
        if R.get(s) is None: note[s] = "not fetched"; continue
        # a day without a trade has no price of its own: dropped here, the last close kept below
        d = R[s].dropna(subset=["open", "high", "low", "close", "adj"]); d = d[(d.close > 0) & (d.open > 0)]; none = int((d.volume.fillna(0) <= 0).sum()); d = d[d.volume > 0]; out = d.index.difference(cal); f = d.adj / d.close; x = pd.DataFrame({k: d[k] * f for k in ("open", "high", "low", "close")} | {"volume": d.volume.fillna(0).astype(float)})
        x["high"], x["low"] = x[["open", "high", "low", "close"]].max(axis=1), x[["open", "high", "low", "close"]].min(axis=1); own = cal[cal >= x.index[0]]; miss = own.difference(x.index); x = x.reindex(own); x["close"] = x.close.ffill()
        for k in ("open", "high", "low"): x[k] = x[k].fillna(x.close)
        x["volume"] = x.volume.fillna(0); lr = np.log(x.close).diff(); sw = x.close.pct_change().rolling(250, min_periods=60).std().shift(1); k = (S / sw).clip(upper=20); pc = np.log(x.close.shift(1)); g = lambda c: (np.log(x[c]) - pc) * k
        y = x[k.notna()].copy(); c = 1000 * np.exp(g("close")[y.index].cumsum()); base = c.shift(1).fillna(1000.)
        for q in ("open", "high", "low"): y[q] = base * np.exp(g(q)[y.index])
        y["close"] = c; note[s] = {"from": str(own[0].date()), "bars": len(own), "days filled": len(miss), "days New York did not have": len(out), "of which quoted without a trade": none, "largest day": round(float(x.close.pct_change().abs().max()), 3), "daily swing": round(float(x.close.pct_change().std()), 4), "factor, middle": round(float(k.median()), 1), "Y price, least and most": [float(f"{y.close.min():.3g}"), float(f"{y.close.max():.3g}")]}
        P[s] = x.assign(k=k, ybar=y.close); at = pd.Series(fake, cal)
        for n, z in ((f"Z{s}", x), (f"Y{s}", y)):
            t = pd.DatetimeIndex(at[z.index]); o = pd.DataFrame({"timestamp": t.strftime("%Y-%m-%d"), "open": z.open.values, "high": z.high.values, "low": z.low.values, "close": z.close.values, "volume": z.volume.values, "close_time": t.strftime("%Y-%m-%d") + " 23:59:59.999", "quote_asset_volume": (z.volume * z.close).values, "number_of_trades": 1, "taker_buy_base_asset_volume": 0, "taker_buy_quote_asset_volume": 0, "ignore": 0})
            assert (t[1:] - t[:-1] == pd.Timedelta("1D")).all(); o.to_csv(B.DATA / f"kraken_{n}USD_1d.csv", index=False); cov["files"][f"kraken_{n}USD_1d.csv"] = [{"start": None, "end": str(t[-1].date()), "source": "fund prices on a made-up calendar, for this study only", "recorded": "2026-12-24"}]
    q = B.DATA / "coverage.tmp"; q.write_text(yaml.safe_dump(cov)); q.replace(B.DATA / "coverage.yaml"); rf = R["%5EIRX"].close.reindex(cal.union(R["%5EIRX"].index)).ffill().reindex(cal) / 25200; pd.to_pickle({"P": P, "fake": pd.Series(cal, fake), "rf": rf}, PX); (HERE / "tables/prices.json").write_text(json.dumps(note, indent=1) + "\n"); [print(a, json.dumps(b)) for a, b in note.items()]
def one(k, plan, cr, bt, pool, names, f):
    t = time.time(); cfg = plan.with_name(plan.stem + "_config.json"); dest = D / "raw" / f.name[:14]; shutil.rmtree(dest, ignore_errors=True); dest.mkdir(parents=True); (dest / "config.json").write_bytes(cfg.read_bytes()); ws = cr.coins.plan_warmup(sys.executable, cfg, "1d"); need = max(90, cr.coins.warmup_days(ws))
    def call(c):
        d = cr.coins.dates(c, cr.coins.DATA); 
        if len(d) <= need + 60: return c, 0, None
        w = {"label": "all", "test": {"start": str(max(d[need], START)), "end": str(d[-1])}}; assert cr.coins.left_out(c, w["test"]["start"], w["test"]["end"], data=cr.coins.DATA, days=d, warmup_seconds=ws, bar="1d") is None
        ok, bad = cr.rb.run_part(sys.executable, cfg, cr.rb.protocol(sys.executable, f"{c}USD", "1d", None, [w], [f"{x}USD" for x in names]), [1], dest / f"{c}USD", dest / f"{c}USD" / "windows"); return c, len(ok), bad
    R = list(pool.map(call, names)); subprocess.run([sys.executable, str(B.RS / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True); d = bt.book_days(dest, names); tmp = f.with_suffix(".tmp"); d.to_csv(tmp, index=False, float_format="%.8g", compression="gzip"); tmp.replace(f); shutil.rmtree(dest)
    return sum(n for _, n, _ in R), [c for c, n, b in R if b is None], [(c, str(b)[-300:]) for c, _, b in R if b], need, time.time() - t
def run(limit=None):
    global START; import datetime as dt; cr, bt = B.engine(); q = pd.read_pickle(PX); f = q["fake"]; START = f[f >= "2005-01-01"].index[0].date(); S = json.loads((HERE / "tables/strategies.json").read_text())["run"]; names = sorted(q["P"], key=lambda s: -len(q["P"][s])); todo = [(a, k) for a in "ZY" for k in S if not (OUT / f"{a}_{name(k)}.csv.gz").exists()][:limit]; t0 = time.time(); steps = HERE.parents[3]; print(len(todo), "to run", flush=True)
    with ThreadPoolExecutor(5) as pool, ThreadPoolExecutor(2) as two:       # two strategies at a time share five processes
        def go(a):
            w, k = a; f = OUT / f"{w}_{name(k)}.csv.gz"
            try: n, short, bad, need, s = one(k, steps / S[k]["plan"], cr, bt, pool, [w + x for x in names], f); print(w, k[-60:], f"{n} of {len(names)} runs, warm-up {need} days, {s:.0f} s, too short {short}, failed {len(bad)}", bad[:1], f"| {(time.time() - t0) / 60:.0f} min", flush=True)
            except Exception as e: print("FAILED", w, k[-60:], type(e).__name__, str(e)[:400], flush=True)
        list(two.map(go, todo))
if __name__ == "__main__": a = sys.argv; {"fetch": fetch, "data": data, "run": lambda: run(int(a[2]) if len(a) > 2 else None)}[a[1]]()
