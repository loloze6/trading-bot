"""v28's coin-days, once, for the study's measures: per (day, coin) and strategy, R the return after the engine's costs, P the position at
the previous close, T the share traded (coin_choice/helper/backtest.py `book_days`), from the common records in git: 25 research coins
(hourly strategies on 16), spot prices, 2016 to 2026-08-31. Cached outside git (STUDY_CACHE).
Why this can't leak: finished records of the research years; the position earning day d is the one held at d-1's close."""
import os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
STEPS = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(STEPS / p) for p in ("orchestration/combine/helper", "../../live_preparation/coin_choice/helper", "common")]
import backtest as bt, coins as cn  # noqa
CACHE = Path(os.environ.get("STUDY_CACHE", "/tmp"))
def one(j):
    k, rec = j; return k, bt.book_days(rec, cn.common_record_coins())
def load(version="v28"):
    f = CACHE / f"{version}_days.pkl"
    if f.exists(): return pd.read_pickle(f)
    w, rows = bt.version_books(version)
    jobs = [(k, bt.STEPS / "04_backtest" / rows[k]["run"] / "common/backtests" / rows[k]["id"]) for k in w]
    with ProcessPoolExecutor(4) as ex: got = dict(ex.map(one, jobs))
    x = {n: pd.DataFrame({k: d.set_index(["day", "coin"])[c] for k, d in got.items()}).sort_index() for n, c in (("R", "ret"), ("P", "prev_pos"), ("T", "turn"))}
    x["w"] = pd.Series(w); x["P"], x["T"] = x["P"].fillna(0), x["T"].fillna(0)
    pd.to_pickle(x, f); return x
if __name__ == "__main__":
    import sizing as sz, combine as cb
    v = sys.argv[1] if len(sys.argv) > 1 else "v28"
    x = load(v); w = x["w"][x["R"].columns]
    day = (x["R"] * w).sum(axis=1, min_count=1).dropna().groupby(level="day").mean()
    print(v, x["R"].shape, "after the engine's costs:", cb.stats(day)); f = sz.factors(x["R"], x["P"], w)
    print({k: f[k] for k in ("correlation_factor", "worst_fall_at_the_factors", "max_drawdown_factor")})
