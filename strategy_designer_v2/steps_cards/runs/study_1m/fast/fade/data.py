"""Direction 12, fade: the days of each strategy on each coin, from its finished record (nothing is rerun, nothing is chosen).
  import data; X = data.days("v8")      day, coin, window, ret, prev_pos, turn, gross, fund, seen, key, bar      (cached outside git, ~/fade_cache)
- Records: step 9's common records, 25 coins, 2016 to 2026-08-31, SPOT prices (the live version's strategies have no record on the traded prices). The 4 final coins are never read.
- gross = the day's return + the engine's costs given back (turn x the engine's cost of that coin); paid cost = turn x 9.5 bps; fund = position at the previous close x the day's funding (no rate on file: a long pays 0.0237 % a day, a short receives nothing).
- seen = this coin and window were among those the strategy was CHOSEN on (its own run's record: folders of `04_backtest/<run>/backtests/<id>/<coin>/`); every other day is one it never saw.
Why this can't leak: finished records; the position is the one of the close before."""
import json, os, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE.parents[1])]; os.environ.setdefault("STUDY_CACHE", "/root/study_cache")
import replay_days as rd, fast
bt, cn, STEPS = rd.bt, rd.cn, rd.STEPS; CACHE = Path.home() / "fade_cache"; CACHE.mkdir(exist_ok=True); W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text()); END = {i + 1: w["test"]["end"] for i, w in enumerate(W)}; START = {i + 1: w["test"]["start"] for i, w in enumerate(W)}
FOLDS = {"fold_A", "fold_B", "fold_C", "fold_D"}
def short(k, r): return r["id"].split("_")[0] + "_" + r["id"].split("_", 1)[1].split(".")[-1].split("_")[0] if False else r["id"].split("_")[0] if "." not in r["id"].split("_")[0] else r["id"].split("_")[0]
def tag(r): i = r["id"]; return i.rsplit("_", 1)[0].split("_")[0] + " " + i.rsplit("_", 1)[0].split("_")[-1][:46]
def seen(r):
    """coin -> set of windows it was chosen on; the old folds A to D are the 24 windows of 2018 to 2025 (w7 to w30)"""
    d = STEPS / "04_backtest" / r["run"] / "backtests" / r["id"]; out = {}
    if not d.exists(): return {}
    fm = json.loads((d / "config.json").read_text()) if (d / "config.json").exists() else {}
    for c in d.iterdir():
        if c.is_dir() and c.name.endswith("USD"): out[c.name[:-3]] = {x.name for x in c.iterdir() if x.is_dir()}
    return out
def one(a):
    k, r = a; rec = STEPS / "04_backtest" / r["run"] / "common/backtests" / r["id"]; d = bt.book_days(rec, cn.common_record_coins()); d["coin"] = d.coin.str.removesuffix("USD"); d = d.fillna({"prev_pos": 0, "turn": 0}); d["gross"] = d.ret + d.turn * d.coin.map({c: bt.engine_cost(c) for c in d.coin.unique()}); s = seen(r); y = d.day.dt.year
    folds = any(v & FOLDS for v in s.values()); d["seen"] = d.coin.isin(s) & y.between(2016 if not folds and "w1" in set().union(*s.values()) else 2018, 2025) if s else np.nan; return k, d.assign(key=k, bar=r["bar"], name=tag(r))
def rows(version): w, r = bt.version_books(version); return w, {k: r[k] for k in w}
def days(version):
    f = CACHE / f"{version}.pkl"
    if not f.exists():
        w, R = rows(version)
        with ProcessPoolExecutor(4) as ex: X = pd.concat([d for _, d in ex.map(one, R.items())], ignore_index=True)
        F = fast.cs.funding(pd.date_range(X.day.min(), X.day.max()), sorted(X.coin.unique())); F.index.name = None; F = F.stack(); q = F.reindex(pd.MultiIndex.from_arrays([X.day, X.coin])).to_numpy(); X["fund"] = X.prev_pos * np.where(np.isnan(q), np.where(X.prev_pos > 0, .000237, 0), q); X.to_pickle(f)
    return pd.read_pickle(f)
if __name__ == "__main__":
    for v in ("v8", "v28"):
        X = days(v); w, R = rows(v); print(v, len(w), "strategies", len(X), "coin-days", X.day.min().date(), X.day.max().date())
        if v == "v8":
            for k, r in R.items(): s = seen(r); a = set().union(*s.values()) if s else set(); z = X[X.key == k]; print(f"{tag(r):58}", r["bar"], "chosen on", len(s), "coins,", len(a & FOLDS), "folds,", len(a - FOLDS), "windows", sorted(a - FOLDS, key=lambda t: int(t[1:]))[:1], sorted(a - FOLDS, key=lambda t: int(t[1:]))[-1:], "| seen days of 100:", round(100 * z.seen.astype(float).mean()))
