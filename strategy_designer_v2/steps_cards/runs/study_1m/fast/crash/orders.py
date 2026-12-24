"""Direction 30: the bot's own orders at the 18 hours, one a coin and moment, from the strategies' bar-by-bar records.   VENV_PYTHON crash/orders.py -> crash/orders.json
Moments: the start of each violent hour and its end (the brief's "that hour and the next"), T; two hours in a row share one. Orders leave 20 seconds after.
As spread/at_trades.py draws them (its function `signed` is called on two strategies and must give the same trades): the replay without hindsight of v28, the strategies held in each window with that window's weights; change of position beyond the price's own drift at the END of its bar; added over the
strategies: ONE order a coin. Shares are of the coin's equal part at size 1; SIZE = 9.96, the size of a 20 % worst fall on the traded prices at the paid cost (traded.json); share of the account = order x SIZE / number of coins open that day (bot_positions_from_2022.csv.gz).
Added here: the net position just before, so that an order is split in EXIT (what brings the position nearer to 0) and ENTRY (the rest).
THE HOLE FILLED: the hourly strategies' records do not hold ALGO ATOM BCH CRV DOT FIL GRT LDO PEPE (17 % of all the money traded): their hourly orders come from hourly.py's rerun, on joined prices, checked there against the committed daily file. The live bot's cap (3 x the account) and its rounding are not applied.
Why this can't leak: finished records of the past; no gain is read or shown."""
import gzip, hashlib, json, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
os.environ.setdefault("STUDY_CACHE", "/root/cache/filter"); HERE = Path(__file__).resolve().parent; F = HERE.parent; sys.path[:0] = [str(F / "spread"), str(F), str(F.parent)]
import numpy as np, pandas as pd, replay_days as rd, at_trades as A
jr = rd.jr; SIZE = 9.96
def moments(): h = [pd.Timestamp(x["hour"]) for x in json.loads((HERE / "hours.json").read_text())]; return sorted({t + pd.Timedelta(hours=k) for t in h for k in (0, 1)})
MISS = "ALGO ATOM BCH CRV DOT FIL GRT LDO PEPE".split()
def one(k, more=True):
    """rows at each moment and coin: trade, position before (after the last bar ended by then)"""
    r = jr.ROWS[k]; b = pd.read_csv(jr.up.record_dir(r) / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "position", "value"]); b = b[b.coin.isin([c + "USD" for c in rd.cn.common_record_coins()])]
    if r["bar"] == "1h" and more:
        f = Path("/root/cache/crash/raw") / hashlib.md5(k.encode()).hexdigest()[:12]
        if (f / "done").exists(): b = pd.concat([b[~b.coin.str.removesuffix("USD").isin(MISS)], pd.read_csv(f / "chart_bars.csv.gz", usecols=list(b.columns))])
    b = b.sort_values(["coin", "window", "timestamp"]); t = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None); L = pd.Timedelta(hours={"1d": 24, "4h": 4, "1h": 1}[r["bar"]])
    g = b.groupby(["coin", "window"]); p = b.position.fillna(0); q = g.position.shift(1).fillna(0) * (1 + g.close.pct_change().fillna(0)) / (1 + g.value.pct_change().fillna(0)); s = pd.DataFrame({"coin": b.coin.str.removesuffix("USD"), "day": t.dt.normalize(), "t": t + L, "tr": p - q, "before": q}); out = []
    for T in moments(): x = s[(s.t <= T) & (s.t > T - L)].copy(); now = x.t == T; x["before"] = np.where(now, x.before, x.before + x.tr); x["tr"] = np.where(now, x.tr, 0.); out.append(x.assign(T=T))      # a bar still running at T: its position is the last one decided
    return k, pd.concat(out)
if __name__ == "__main__":
    held = {int(k): v for k, v in json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"].items() if int(k) >= 18}; W = json.loads((rd.STEPS / "04_backtest/windows/research_2016.json").read_text()); names = sorted({h for v in held.values() for h in v}); by = {jr.ROWS[n]["bar"]: n for n in names}
    for n in (by["1h"], by["1d"]): s = A.signed(n)[1]; s = s[s.t.isin(moments())].set_index(["t", "coin"]).tr.sort_index(); m = one(n, False)[1]; m = m[(m.tr.abs() > 1e-9) & (m.day >= "2022-01-01")].set_index(["T", "coin"]).tr.sort_index(); assert len(s) == len(m) and np.allclose(s, m), n
    with ProcessPoolExecutor(4) as ex: D = dict(ex.map(one, names))
    alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); out = []
    for k, hs in held.items():
        a, z = W[k]["test"]["start"], W[k]["test"]["end"]
        if not any(pd.Timestamp(a) <= T <= pd.Timestamp(z) + pd.Timedelta("1D") for T in moments()): continue
        for h, v in jr.weights(hs, None, "erc", frozenset(range(1, k + 1)), alls).items(): x = D[h]; x = x[(x.day >= a) & (x.day <= z)]; out.append(x.assign(tr=x.tr * v, before=x.before * v))
    x = pd.concat(out).groupby(["T", "coin"])[["tr", "before"]].sum().reset_index(); n = pd.read_csv(F / "bot_positions_from_2022.csv.gz", usecols=["day", "coin"], parse_dates=["day"]).groupby("day").coin.nunique(); x["n"] = x["T"].dt.normalize().map(n).astype(int); k = SIZE / x.n; x["order"], x["pos"] = x.tr * k, x.before * k; back = -np.sign(x.pos) * x.order; x["exit"] = np.clip(back, 0, x.pos.abs()); x = x[x.order.abs() > 1e-6]
    o = [{"T": str(r["T"]), "coin": r.coin, "side": 1 if r.order > 0 else -1, "share": round(abs(r.order), 6), "exit": round(r.exit, 6), "pos": round(r.pos, 6)} for _, r in x.iterrows()]; (HERE / "orders.json").write_text("[\n" + ",\n".join(json.dumps(r) for r in o) + "\n]\n")
    s = pd.DataFrame(o); print(len(s), "orders at", s["T"].nunique(), "of", len(moments()), "moments; share of the account ordered at a moment, %:"); print((100 * s.groupby("T").agg(ordered=("share", "sum"), exits=("exit", "sum"), largest=("share", "max"))).round(1).assign(orders=s.groupby("T").size()).to_string()); print("largest order, % of the account:", round(100 * s.share.max(), 1))
