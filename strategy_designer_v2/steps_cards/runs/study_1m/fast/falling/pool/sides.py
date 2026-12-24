"""Direction 25 (b): every idea ever tried with bars (choose's 748), its LONG and its SHORT side apart.   VENV_PYTHON sides.py   -> ~/fade_cache/sides.pkl : {idea: frame day x (long, short) x (gross, cost, on)}
Read from the idea's own bars (chart_bars: close, position as a share of its money, value): a bar's gain before costs = the value's change + the engine's costs given back, credited to the side held at the bar before; a bar's trade (share traded x 9.5 bps) to the side held before,
or to the side entered if there was none. Day = the average over the idea's coins open that day. Funding: a long pays 0.0237 % a day by the time held, a short receives nothing. Check: long + short less costs gives choose's own days back.
A coin whose account ends at 0 or under (16 records: shorts in the spikes of DOGE, XRP, TRX) loses what it had left that bar and holds nothing to the end of its window; the engine's percentages after it are nonsense. choose's cache is cleaned the same way (ideas_clean.pkl).
Why this can't leak: finished records; the side is the one held before the bar."""
import sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parents[1] / "fade")]; import data; bt, STEPS = data.bt, data.STEPS; F = Path.home() / "fade_cache/sides.pkl"
def one(a):
    key, f = a; b = pd.read_csv(f, usecols=["coin", "window", "timestamp", "close", "position", "value"]); b = b[~b.coin.isin([c + "USD" for c in ("ICP", "CVX", "QNT", "MANA")])]
    if b.empty: return key, None
    b["position"] = b.position.fillna(0.); b = b.sort_values(["coin", "window", "timestamp"]); g = b.groupby(["coin", "window"]); prev = g.position.shift(1); dead = (b.value <= 0).groupby([b.coin, b.window]).cumsum(); first = (b.value <= 0) & (dead == 1); vr, cr = g.value.pct_change().where(~first, -1.), g.close.pct_change(); vr = vr.where((dead == 0) | first, 0.); turn = bt.traded(b.position, prev, cr, vr).fillna(0); turn = turn.where(dead == 0, 0.); prev = prev.where((dead == 0) | first, 0.).fillna(0); b["t"] = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None); b["day"] = b.t.dt.normalize()
    step = b.t.diff().median() / pd.Timedelta("1D"); cost = b.coin.str.removesuffix("USD").map({c: bt.engine_cost(c) for c in b.coin.str.removesuffix("USD").unique()}); gross = vr.fillna(0) + turn * cost; side = np.sign(np.where(prev != 0, prev, b.position.where(dead == 0, 0.))); b = b.assign(G=gross, C=turn * 9.5e-4, side=side, P=prev.abs()); out = {}
    b = b[vr.notna()].drop_duplicates(['coin', 't']); n = b.groupby(["day", "coin"]).size().groupby("day").size()
    for s, l in ((1, "long"), (-1, "short")): z = b[b.side == s].groupby("day").agg(gross=("G", "sum"), cost=("C", "sum"), on=("P", "max"), held=("P", "sum")).reindex(n.index).fillna(0); out[l] = pd.DataFrame({"gross": z.gross / n - (z.held / n * step * .000237 if s > 0 else 0), "cost": z.cost / n, "on": z.on > 0})
    return key, pd.concat(out, axis=1)
if __name__ == "__main__":
    fs = {}
    for f in sorted(STEPS.glob("04_backtest/*/backtests/*/chart_bars.csv.gz")): fs[f.parent.name] = f
    I = pd.read_pickle(Path.home() / "fade_cache/ideas.pkl"); fs = {k: f for k, f in fs.items() if k in I}
    with ProcessPoolExecutor(3) as ex: D = {k: v for k, v in ex.map(one, fs.items(), chunksize=8) if v is not None}
    pd.to_pickle(D, F); pd.to_pickle({k: pd.DataFrame({'net': v['long'].gross + v['short'].gross - v['long'].cost - v['short'].cost, 'on': v['long'].on | v['short'].on}) for k, v in D.items()}, F.with_name('ideas_clean.pkl')); r = pd.Series({k: (v["long"].gross + v["short"].gross - v["long"].cost - v["short"].cost).corr(I[k].net) for k, v in D.items()}); d = pd.Series({k: 36500 * float((v["long"].gross + v["short"].gross - v["long"].cost - v["short"].cost).mean() - I[k].net.mean()) for k, v in D.items()})
    print(len(D), "ideas; link with choose's days: lowest", round(r.min(), 4), "middle", round(r.median(), 5), "| gap in points a year: middle", round(d.abs().median(), 3), "largest", round(d.abs().max(), 2)); a = {s: sum(int(v[s].on.sum() >= 24) for v in D.values()) for s in ("long", "short")}; print("sides with 24 days or more:", a, "both:", sum(int(v["long"].on.sum() >= 24 and v["short"].on.sum() >= 24) for v in D.values()))
