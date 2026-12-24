"""Does the fault of Kraken Futures' candles (a bar's high or low can be the last trade of the bar before) touch what trades today? The live portfolio v8_24coins has 15 strategies; none reads an
open, two read a day's high and low: 077-01.b1 (weight 0.333) and 030-03...d1 (0.1). The two of the replay already rebuilt that read them are added.
  CACHE=DIR [PRICE_SERIES=joined] VENV_PYTHON live_high_low.py [engine]   -> live_high_low.json     (needs fetch_high_low.py; "engine": first, my rebuild of the two against the bot's own engine on 6 coins)
Each on 19 of the 24 live coins (those of the 25 research coins), daily bars, Futures' first day to 2026-08-31, one unbroken run a coin, engine's costs, volume of Futures as the live bot reads:
  READ   the trade candles, as the bot reads them           OWN   the same closes, high and low from the day's own trades only: the fault alone
  MARK   high, low and close from the mark                  gains: READ against OWN paid at the last trade; READ against MARK both paid at the mark
A position differs when it is 0.01 of the coin's money or more away. Written before the result: the fault matters if more than 1 held day in 20 differs, or the gain moves by more than 10 % of itself.
Why this can't leak: every signal is a window ending at the bar, a position earns from the next close; days to 2026-08-31, already read for finding 11; nothing is chosen."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import rebuild_bot as R
from fetch_high_low import D, LIVE, hours
from my_judge import DATA, ROOT
sys.path.insert(0, str(ROOT / "trading-bot")); from tools.join_kraken_prices import futures_rows, join_day
A = "live 077-01.b1, weight 0.333"; B = "live 030-03 d1, weight 0.1"; NAMES = {A: 1, B: 1, "replay fb133fa87036": 1, "replay b21271d29d7c": 1}
def forecast(name, d):
    if name.startswith("replay"): return R.forecast(name.split()[1], d)
    c, h, l, v = d.close, d.high, d.low, d.volume; w = h - l
    if name == B: return (20 * (R.graded(((h - c) / w).where(w > 0, .5), 60, 20) / 20) ** 3).where(v / v.shift(1).rolling(20).mean() >= 2, 0.0)
    q = ((c - c.shift(1)) / c).rolling(90).std(); high = q.rolling(366).apply(lambda x: (x <= x[-1]).mean(), raw=True) > .5
    on = (w / w.rolling(30).mean() >= 1) & (((c - l) / w).where(w > 0, .5) < .5) & (R.streak(c > c.rolling(200).mean()) < 20) & high & (R.streak(high) >= 20)
    return R.graded(w / c / (c / c.shift(1) - 1).rolling(30).std(), 60, 20).clip(lower=0).where(on, 0.0)
def joined(c): d = pd.read_csv(DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "open", "high", "low", "close", "volume"]); d.index = pd.to_datetime(d.timestamp.str[:10]); return d[~d.index.duplicated()][:"2026-08-31"].drop(columns="timestamp")
def run(name, d, a, pay=None):
    """positions decided on d, held from day a; paid at `pay` (closes)"""
    f = forecast(name, d).fillna(0); vol = (d.close / d.close.shift(1) - 1).rolling(60).std() * 365 ** .5; m = d.index >= a; p = (d.close if pay is None else pay)[m].to_numpy(); sl = R.SLIP["slippage_bps"]
    return f[m], vol[m], p, NAMES[name], sl
def held(name, d, a, pay, c):
    f, vol, p, n, sl = run(name, d, a, pay); o = R.account(f.to_numpy(), vol.to_numpy(), p, p, n, sl.get(c + "USD", sl["default"]) / 1e4, R.SLIP["fee_bps"] / 1e4); x = pd.DataFrame(o, f.index, ["pos", "V"]); return x.pos, x.V.pct_change().fillna(0)
def coin(j):
    name, c, own = j; d = joined(c); s = pd.Timestamp(join_day(futures_rows(f"{c}USD", ROOT / "trading-bot/local_data")[0])); h = hours(c); fv = h.volume.groupby(h.index.normalize()).sum(); d.loc[d.index >= s, "volume"] = fv.reindex(d.index[d.index >= s]).fillna(0)
    o = d.copy(); w = own[(own.coin == c) & (own.trades > 0) & (own.day >= s)].set_index("day"); w = w[w.index.isin(o.index)]; o.loc[w.index, "high"] = w.high; o.loc[w.index, "low"] = w.low
    k = pd.read_pickle(D / "mark_hl" / f"{c}.pkl"); g = k.groupby(k.index.normalize()); K = pd.DataFrame({"high": g.high.max(), "low": g.low.min(), "close": g.close.last(), "n": g.close.size()}); K = K[(K.n == 24) & (K.index >= s)]; e = d.copy(); i = e.index.intersection(K.index); e.loc[i, ["high", "low", "close"]] = K.loc[i, ["high", "low", "close"]].to_numpy()
    r = {}; a = s
    for t, bars, pay in (("READ", d, None), ("OWN", o, None), ("READ at the mark", d, e.close), ("MARK", e, None)): r[t] = held(name, bars, a, pay, c)
    return name, c, r, len(w)
def engine():
    import os; assert os.environ.get("PRICE_SERIES") == "joined"
    sys.path.insert(0, str(Path(__file__).resolve().parents[2])); import joined_replay as jo
    _, rows = jo.bt.version_books("v8"); pf = json.loads((ROOT / "trading-bot/portfolios/v8_24coins/portfolio.json").read_text())["strategies"]; out = {}
    for n, tag in ((A, "077-01.b1_"), (B, "030-03_heavy")):
        k = next(s["research"]["key"] for s in pf if tag in s["config"]); d, sec, bad = jo.one((k, list(range(20, 42, 3)), rows[k]), ["ADA", "GRT", "NEAR", "BTC", "TRX", "LTC"], out="x"); gap = []; same = tot = act = 0
        for (c, wd), q in d.groupby(["coin", "window"]):
            w = R.W[int(wd[1:]) - 1]["test"]; j = joined(c[:-3]); f, vol, p, N, sl = run(n, j, w["start"]); m = f.index <= w["end"]; o = R.account(f[m].to_numpy(), vol[m].to_numpy(), p[m], p[m], N, sl.get(c, sl["default"]) / 1e4, R.SLIP["fee_bps"] / 1e4); x = pd.Series(o[:, 0], f.index[m]).shift(1).reindex(pd.to_datetime(q.day)).to_numpy()
            g = np.abs(x - q.prev_pos.to_numpy()); tot += len(g); act += int((q.prev_pos != 0).sum()); same += int((g < 1e-4).sum()); gap.append(np.nanmax(g))
        out[n] = {"coin-days": tot, "held": act, "same position": same, "largest gap": float(max(gap)), "not run": bad}
    return out
if __name__ == "__main__":
    F = Path(__file__).with_suffix(".json"); res = json.loads(F.read_text()) if F.exists() else {}
    if "engine" in sys.argv: res["my rebuild against the engine, joined series"] = engine(); print(json.dumps(res, indent=1)); F.write_text(json.dumps(res, indent=1) + "\n"); sys.exit()
    own = pd.read_pickle(D / "own_hl.pkl"); P = {}
    with ProcessPoolExecutor(4) as ex:
        for n, c, r, _ in ex.map(coin, [(n, c, own) for n in NAMES for c in LIVE]): P[n, c] = r
    sh = lambda x: round(float(x.mean() / x.std() * 365 ** .5), 2)
    for n in NAMES:
        g = {}
        for one, two in (("READ", "OWN"), ("READ at the mark", "MARK")):
            a = pd.DataFrame({c: P[n, c][one][0] for c in LIVE}); b = pd.DataFrame({c: P[n, c][two][0] for c in LIVE}); ra, rb = (pd.DataFrame({c: P[n, c][t][1] for c in LIVE}).mean(axis=1) for t in (one, two)); either = (a.abs() > 1e-9) | (b.abs() > 1e-9); diff = (a - b).abs() >= .01
            g[f"{one} / {two}"] = {"coin-days held in either": int(either.sum().sum()), "positions that differ": int(diff.sum().sum()), "%": round(100 * float(diff.sum().sum() / either.sum().sum()), 1), "money placed otherwise, % of what is held": round(100 * float((a - b).abs().sum().sum() / a.abs().sum().sum()), 1), "of them held in one only": int((diff & ((a.abs() > 1e-9) != (b.abs() > 1e-9))).sum().sum()),
                "gain, sum of days in points": [round(100 * float(x.sum()), 1) for x in (ra, rb)], "sharpe": [sh(ra), sh(rb)], "by year, points": {int(y): [round(100 * float(x[x.index.year == y].sum()), 1) for x in (ra, rb)] for y in range(2022, 2027)}, "coins that differ most": diff.sum().sort_values(ascending=False).head(5).to_dict()}
        res[n] = g
    print(json.dumps(res, indent=1)); F.write_text(json.dumps(res, indent=1) + "\n")
