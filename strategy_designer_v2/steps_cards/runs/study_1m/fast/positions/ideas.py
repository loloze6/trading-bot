"""The 21 ideas of RUN.md, 2022 to 2024.   /root/venv/bin/python -W ignore positions/ideas.py run   -> positions/judged/<name>.json, positions/tables/ideas.json
Why this can't leak: `known` moves each value known at hour H to the bar that CLOSES at H, and fast.judge earns from the next bar; the rows of the metrics count 10 minutes after their stamp (fetch_metrics.py);
usual swings and means use the past 30 days only; the volatility index is read at the close of its hour; nothing after 2024-12-31 is on disk."""
import json, sys, urllib.request
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent)); import fast, fetch_metrics as FM
R = {"window": 720, "min_periods": 480}; NAME = lambda c: "1000PEPEUSDT" if c == "PEPE" else c + "USDT"
def metrics(coins, name=NAME):
    X = {c: FM.load(name(c)) for c in coins if (FM.D / f"{name(c)}.npz").exists()}; out = {}
    for k in FM.COLS: d = pd.DataFrame({c: x[k].where((x.age <= 70) & (x[k] > 0)) for c, x in X.items()}).asfreq("h"); out[k] = d
    return out
def known(f, C): return f.reindex(C.index + pd.Timedelta("1h")).set_axis(C.index).reindex(columns=C.columns)      # the value known when the bar closes
def index_btc():
    f = Path("/root/pos_data/dvol.csv")
    if not f.exists():
        t, end, out = 1616544000000, 1735689600000 - 1, {}
        while t < end:
            q = json.load(urllib.request.urlopen(urllib.request.Request(f"https://www.deribit.com/api/v2/public/get_volatility_index_data?currency=BTC&resolution=3600&start_timestamp={t}&end_timestamp={min(t + 900 * 3600000, end)}", headers={"User-Agent": "research-client"}), timeout=60))["result"]["data"]
            out.update({r[0]: r[4] for r in q}); t += 900 * 3600000
        pd.Series(out).sort_index().to_csv(f, header=False)
    d = pd.read_csv(f, header=None, index_col=0).iloc[:, 0]; d.index = pd.to_datetime(d.index, unit="ms") + pd.Timedelta("1h"); return d[~d.index.duplicated()].asfreq("h")     # stamped by its end
zc = lambda x: x / x.rolling(**R).std(); zl = lambda x: (x - x.rolling(**R).mean()) / x.rolling(**R).std()
def keep(s, h): return s.where(s != 0).ffill(limit=h - 1).fillna(0) if h > 1 else s.fillna(0)
def rank(x, C):
    z = x[C.index.hour == 23]; n = z.notna().sum(axis=1); p = z.rank(axis=1, pct=True); w = (p > 2 / 3) * 1.0 - (p <= 1 / 3) * 1.0; return w.where(n >= 9, 0).where(z.notna(), 0).reindex(C.index).ffill(limit=23).fillna(0)
def highs(C, ok_long=None, ok_short=None, a=480, b=240):
    hi, lo, xh, xl = C.rolling(a, min_periods=a * 3 // 4).max(), C.rolling(a, min_periods=a * 3 // 4).min(), C.rolling(b, min_periods=b * 3 // 4).max(), C.rolling(b, min_periods=b * 3 // 4).min(); out = {}
    yes = pd.DataFrame(True, C.index, C.columns); ok_long, ok_short = yes if ok_long is None else ok_long, yes if ok_short is None else ok_short
    for c in C:
        v, H, L, X, Y, ol, os_ = (k[c].to_numpy() for k in (C, hi, lo, xh, xl, ok_long, ok_short)); w = np.zeros(len(v)); s = 0
        for i in range(len(v)):
            if s > 0 and v[i] <= Y[i] or s < 0 and v[i] >= X[i]: s = 0
            if s == 0 and v[i] >= H[i] and ol[i]: s = 1
            elif s == 0 and v[i] <= L[i] and os_[i]: s = -1
            w[i] = s
        out[c] = w
    return pd.DataFrame(out, C.index)
def ideas(C, m, k=1.0):
    """name -> position frame. k stretches every length (neighbours: 2/3 and 4/3)."""
    n = lambda h: max(1, round(h * k)); O = np.log(known(m["oi"], C)); P = np.log(C); al, big = np.log(known(m["all_n"], C)), np.log(known(m["top_size"], C)); usd = np.log(known(m["oi_usd"], C)); out = {}
    for h in (4, 24, 72):
        dp, do = zc(P - P.shift(n(h))), zc(O - O.shift(n(h))); mv = np.sign(dp).where(dp.abs() > 1, 0); out[f"new_{h}"] = keep(mv.where(do > 1, 0), n(h)); out[f"closing_{h}"] = keep(-mv.where(do < -1, 0), n(h))
    c = zl(al); g = zl(big - al)
    for h in (24, 120): out[f"crowd_{h}"] = keep(-np.sign(c).where(c.abs() > 2, 0), n(h)); out[f"large_{h}"] = keep(np.sign(g).where(g.abs() > 2, 0), n(h))
    out["crowd_rank"], out["large_rank"] = rank(-c, C), rank(g, C)
    for a, h in ((1, 4), (1, 24), (4, 24)): do = zc(O - O.shift(n(a))); out[f"forced_{a}_{h}"] = keep(-np.sign(P - P.shift(n(a))).where(do < -4, 0), n(h))
    out["full"] = keep(-1.0 * ((zl(usd) > 2) & (P > P.shift(720))), n(120)); V = known(index_btc().to_frame("BTC"), C[["BTC"]]).BTC; on = C.notna() * 1.0
    dv = np.log(V) - np.log(V.shift(n(24))); out["fear_jump"] = on.mul(keep((zc(dv) > 2) * 1.0, n(24)), axis=0)
    sw = P.BTC.diff().rolling(720, min_periods=480).std() * (24 * 365) ** .5 * 100; e = V - sw; out["fear_paid"] = on.mul((e > e.rolling(180 * 24, min_periods=90 * 24).median()) * 1.0, axis=0)
    a, b = n(480), n(240); out["high_alone"] = highs(C, None, None, a, b); d5 = O - O.shift(n(120)); out["high_new"] = highs(C, d5 > 0, d5 > 0, a, b); out["high_uncrowded"] = highs(C, c < 0, c > 0, a, b)
    return {q: w.where(C.notna()) for q, w in out.items()}
def one(a): return a[0], fast.judge(a[1], a[2], a[0], save=False, verbose=False)
def line(j): a, b = j["as decided"], j["1 bar late"]; return {"sharpe": a["sharpe"], "t": a["t"], "before costs": a["sharpe before costs"], "years": a["sharpe by year"], "late": b["sharpe"], "trades a day": a["trades a day"], "right": a["right, of 100"], "after costs, bps a trade": a["after costs"], "a dollar traded, bps": a["earned per dollar traded, bps (cost 9.5)"], "long, short": a["longs, shorts: after costs, bps"], "at work %": a["money at work %"], "bot, with it": [a.get("beside the bot", {}).get(x) for x in ("bot", "with a quarter of the risk in it")]}
if __name__ == "__main__":
    px = fast.panel("1h", late=True); C = px["close"]["2021-03":]; assert C.index[-1] < pd.Timestamp("2025-01-01"); m = metrics(C.columns); I = ideas(C, m); assert len(I) == 21; q = {"close": C, "bar": "1h", "from": px["from"], "read": px["read"]}; T = {}
    with ProcessPoolExecutor(3) as ex:
        for n, j in ex.map(one, [(n, w, q) for n, w in I.items()]): (HERE / "judged").mkdir(exist_ok=True); (HERE / "judged" / f"{n}.json").write_text(json.dumps(j, indent=1) + "\n"); T[n] = line(j) if "as decided" in j else {"no trade": True}; y = T[n].get("years", {}); T[n]["PASSES"] = bool((T[n].get("t") or 0) >= 2.9 and (T[n]["late"] or 0) > 0 and all((y.get(k) or 0) > 0 for k in (2022, 2023, 2024))); print(n, json.dumps(T[n]), flush=True)
    (HERE / "tables/ideas.json").write_text(json.dumps(T, indent=1) + "\n")
