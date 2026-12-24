"""The candle fault (candle_check.py) on the two 4h strategies of v28 that read a high: 133-01...g2 (weight 0.030 of 1) and 019-03...b1 (0.008). Not live; asked before v28 goes live.
  CACHE=DIR [PRICE_SERIES=joined] VENV_PYTHON v28_4h_high.py fetch | engine | (nothing)   -> v28_4h_high.json
Both read the highest high of the 6 (12) bars BEFORE the current one, nothing else of a high, low or open. An old trade in a bar is the close of the bar before: inside the stretch it is a trade of the
stretch, so it matters only in the stretch's first bar, when it is above everything after it. "fetch" asks the executions for those bars alone and gives each its own highest trade.
READ (as the bot reads) against OWN (own trades only), closes and volumes unchanged, joined series, 19 of the 24 coins (the research ones), Futures' first day to 2026-08-31, engine's costs.
Set before the result, as in live_high_low.py: it matters if more than 1 held bar in 20 differs (by 0.01 of the coin's money or more), or the gain moves by more than a tenth of itself.
Why this can't leak: windows end at the bar, a position earns from the next close; days already read for finding 11; nothing is chosen."""
import json, os, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import rebuild_bot as R
from candle_check import get
from fetch_high_low import D, LIVE, S, hours
from my_judge import DATA, ROOT
sys.path.insert(0, str(ROOT / "trading-bot")); from tools.join_kraken_prices import futures_rows, join_day
G = "133-01 g2, 6 bars"; H = "019-03 b1, 12 bars"; HOLD = {G: 3, H: 18}; F = Path(__file__).with_suffix(".json")
def joined(c): d = pd.read_csv(DATA / f"kraken_{c}USD_4h.csv", usecols=["timestamp", "high", "close", "volume"]); d.index = pd.to_datetime(d.timestamp); return d[~d.index.duplicated()][:"2026-08-31 23:59"].drop(columns="timestamp")
def start(c): return pd.Timestamp(join_day(futures_rows(f"{c}USD", ROOT / "trading-bot/local_data")[0]))
def forecast(name, d):
    n = 6 if name == G else 12; top = d.high.rolling(n).max().shift(1); x = (d.close - top) / top * 100; f = R.graded(x, 60, 20).clip(lower=0)
    if name == H: return f.where(d.close > d.close.shift(180), 0.0)
    v = d.volume / d.volume.rolling(30).mean().shift(1) - 1; nxt = (d.index + (d.index.to_series().diff().to_numpy())).hour
    return ((f + R.graded(v, 60, 20).clip(lower=0)) / 2).where((x > 0) & (v > 0) & (nxt >= 8) & (nxt <= 16), 0.0)
def held(name, d, a, z, c):
    f = forecast(name, d).fillna(0); vol = (d.close / d.close.shift(1) - 1).rolling(360).std() * 2190 ** .5; m = (d.index >= a) & (d.index <= z); p = d.close[m].to_numpy(); sl = R.SLIP["slippage_bps"]
    o = R.account(f[m].to_numpy(), vol[m].to_numpy(), p, p, HOLD[name], sl.get(c + "USD", sl["default"]) / 1e4, R.SLIP["fee_bps"] / 1e4); x = pd.DataFrame(o, d.index[m], ["pos", "V"]); return x.pos, x.V.pct_change().fillna(0)
def todo(c):
    h = hours(c); h = h[h.index >= start(c)]; h["old"] = h.close.shift(1); g = h.groupby(h.index.floor("4h")); top = g.high.max(); nxt = pd.concat([top.shift(-i) for i in range(1, 6)], axis=1).max(axis=1); old = g.old.first(); r = []
    for b in top.index[(top == old) & (old > nxt)]:
        q = h[(h.index >= b) & (h.index < b + pd.Timedelta(hours=4))]; t = q[q.volume > 0]
        if not len(t): continue                       # nobody traded: the last price stands
        U = max([t.close.iloc[0]] + list(q.high[q.index > t.index[0]]))
        if old[b] > U: r.append((c, b, t.index[0], U))
    return r
def own(j):
    c, b, h, U = j; a = int(h.timestamp() * 1000); e = get(f"https://futures.kraken.com/api/history/v3/market/PF_{S(c)}USD/executions?since={a}&before={a + 3600000}&sort=asc")["elements"]; p = [float(x["event"]["Execution"]["execution"]["price"]) for x in e]; return c, b, max([U] + p), len(p)
def coin(j):
    n, c, w = j; d = joined(c); o = d.copy(); w = w[(w.coin == c) & (w.trades > 0)].set_index("bar"); w = w[w.index.isin(o.index)]; o.loc[w.index, "high"] = np.minimum(w.high, o.high[w.index]); a = start(c); return n, c, held(n, d, a, "2026-08-31 23:59", c), held(n, o, a, "2026-08-31 23:59", c), len(w)
def engine():
    assert os.environ.get("PRICE_SERIES") == "joined"; sys.path.insert(0, str(Path(__file__).resolve().parents[2])); import joined_replay as jo; out = {}
    pf = json.loads((ROOT / "trading-bot/portfolios/v28_24coins/portfolio.json").read_text())["strategies"]; _, rows = jo.bt.version_books("v28")
    for n, tag in ((G, "133-01"), (H, "019-03")):
        k = next(s["research"]["key"] for s in pf if tag in s["config"]); d, _, bad = jo.one((k, [21, 25, 29, 33, 37, 41], rows[k]), ["ADA", "GRT", "BTC", "TRX"], out="x"); tot = act = same = 0; big = 0.
        for (c, wd), q in d.groupby(["coin", "window"]):
            w = R.W[int(wd[1:]) - 1]["test"]; pos, _ = held(n, joined(c[:-3]), w["start"], w["end"] + " 23:59", c[:-3]); x = pos.groupby(pos.index.normalize()).last().shift(1).reindex(pd.to_datetime(q.day)).to_numpy(); g = np.abs(x - q.prev_pos.to_numpy()); tot += len(g); act += int((q.prev_pos != 0).sum()); same += int((g < 1e-4).sum()); big = max(big, float(np.nanmax(g)))
        out[n] = {"coin-days": tot, "held": act, "same position": same, "largest gap": big, "not run": bad}
    return out
if __name__ == "__main__":
    res = json.loads(F.read_text()) if F.exists() else {}; what = sys.argv[1] if len(sys.argv) > 1 else ""
    if what == "fetch":
        J = [j for c in LIVE for j in todo(c)]; print("bars to look at", len(J), flush=True)
        with ThreadPoolExecutor(10) as ex: x = pd.DataFrame(list(ex.map(own, J)), columns=["coin", "bar", "high", "trades"]); x.to_pickle(D / "own_4h.pkl"); print("done", len(x), int((x.trades == 0).sum()), int((x.trades >= 1000).sum())); sys.exit()
    if what == "engine": res["my rebuild against the engine"] = engine()
    else:
        w = pd.read_pickle(D / "own_4h.pkl"); P = {}; sh = lambda x: round(float(x.mean() / x.std() * 2190 ** .5), 2)
        with ProcessPoolExecutor(3) as ex:
            for n, c, a, b, k in ex.map(coin, [(n, c, w) for n in HOLD for c in LIVE]): P[n, c] = (a, b)
        res["bars corrected"] = len(w)
        for n in HOLD:
            a, b = (pd.DataFrame({c: P[n, c][i][0] for c in LIVE}).fillna(0) for i in (0, 1)); ra, rb = (pd.DataFrame({c: P[n, c][i][1] for c in LIVE}).fillna(0).mean(axis=1) for i in (0, 1)); e = (a.abs() > 1e-9) | (b.abs() > 1e-9); f = (a - b).abs() >= .01
            res[n] = {"coin-bars held in either": int(e.sum().sum()), "positions that differ": int(f.sum().sum()), "%": round(100 * float(f.sum().sum() / e.sum().sum()), 1), "held in one only": int((f & ((a.abs() > 1e-9) != (b.abs() > 1e-9))).sum().sum()), "money placed otherwise, %": round(100 * float((a - b).abs().sum().sum() / a.abs().sum().sum()), 1), "gain, points, as read / corrected": [round(100 * float(x.sum()), 1) for x in (ra, rb)], "sharpe": [sh(ra), sh(rb)], "by year": {int(y): [round(100 * float(x[x.index.year == y].sum()), 1) for x in (ra, rb)] for y in range(2022, 2027)}, "coins that differ most": f.sum().sort_values(ascending=False).head(4).to_dict()}
    print(json.dumps(res, indent=1)); F.write_text(json.dumps(res, indent=1) + "\n")
