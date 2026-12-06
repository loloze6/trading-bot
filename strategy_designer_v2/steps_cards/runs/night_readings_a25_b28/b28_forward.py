"""B28: the forward picture beside each regime; and A25 (a): the coin-days of unknown regime by cause, on the market.

  VENV_PYTHON runs/night_readings_a25_b28/b28_forward.py      writes runs/night_readings_a25_b28/b28_forward.json

The 25 portfolio coins (common/coins.py, portfolio_group; never the final coins), their daily closes, each day's regime
by the rule in force (regime.coin_regime, imported unchanged), on the days of the research windows
(04_backtest/windows/research_2016.json) from each coin's first usable day (its 90th). The forward return: from the
day's close to the close 20 days later, kept only when that later day is still inside the research windows' span (no
close after the last research window is read). Why this cannot leak: a reading after the fact of what followed each
label; the forward return is never an input to any decision, rule or prompt (it is the question B28 asks about).
"""
import json, sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "common"))
import regime as R  # noqa: E402
import coins as C  # noqa: E402

DATA = C.DATA
H = 20
W = json.loads((STEPS / "04_backtest" / "windows" / "research_2016.json").read_text())
START, END = pd.Timestamp(W[0]["test"]["start"]), pd.Timestamp(W[-1]["test"]["end"])


def frame():
    out = []
    for coin in C.portfolio_group():
        f = Path(DATA) / f"kraken_{coin}USD_1d.csv"
        px = pd.read_csv(f, usecols=["timestamp", "close"])
        px["day"] = pd.to_datetime(px.timestamp)
        px = px.set_index("day").close.astype(float)
        px = px[px.index <= END]                                  # nothing after the last research window
        st = R.coin_regime(px)
        d = pd.DataFrame({"close": px, "trend": st.trend, "agitation": st.agitation, "regime": st.regime})
        d["history"] = np.arange(1, len(d) + 1)
        d["fwd20"] = d.close.shift(-H) / d.close - 1
        d["fwd1"] = d.close.shift(-1) / d.close - 1
        later = pd.Series(d.index, index=d.index).shift(-H)
        d.loc[~(later <= END), "fwd20"] = np.nan
        first_usable = d.index[0] + pd.Timedelta(days=90)
        d = d[(d.index >= max(START, first_usable)) & (d.index <= END)]
        out.append(d.assign(coin=coin))
    return pd.concat(out).reset_index()


def describe(x):
    x = x.dropna()
    if not len(x):
        return {}
    return {"n": int(len(x)), "mean": float(x.mean()), "median": float(x.median()), "above0": float((x > 0).mean()),
            "p10": float(x.quantile(.1)), "p90": float(x.quantile(.9))}


def main():
    d = frame()
    res = {"coins": C.portfolio_group(), "horizon_days": H, "coin_days": int(len(d))}
    # A25 (a) on the market: why a day is unknown
    unk = d.regime == R.UNKNOWN
    cause = np.select([(d.trend == R.UNKNOWN) & (d.history < 220), (d.agitation == R.UNKNOWN) & (d.history < 475),
                       d.agitation == R.UNKNOWN, d.trend == R.UNKNOWN], ["trend warm-up", "agitation warm-up",
                       "agitation unsettled", "trend unknown, other"], "known")
    d["cause"] = cause
    res["unknown_share"] = float(unk.mean())
    res["by_cause"] = d.cause.value_counts().to_dict()
    res["by_year_cause"] = {str(k): v for k, v in d.groupby([d.day.dt.year, "cause"]).size().unstack(fill_value=0).to_dict("index").items()}
    res["unknown_share_by_coin"] = d.groupby("coin").apply(lambda g: [float((g.regime == R.UNKNOWN).mean()),
                                                                       float((g.cause == "agitation unsettled").mean()),
                                                                       int(len(g))]).to_dict()
    # how long an "agitation unsettled" stretch lasts (consecutive days per coin)
    s = (d.cause == "agitation unsettled").astype(int)
    runs = []
    for coin, g in d.groupby("coin"):
        v = (g.cause == "agitation unsettled").to_numpy()
        n = 0
        for x in v:
            if x:
                n += 1
            elif n:
                runs.append(n); n = 0
        if n:
            runs.append(n)
    res["unsettled_stretch_days"] = {"count": len(runs), "median": float(np.median(runs)), "mean": float(np.mean(runs)),
                                     "p90": float(np.quantile(runs, .9))}
    # B28: the forward picture
    res["forward20_by_regime"] = {k: describe(g.fwd20) for k, g in d.groupby("regime")}
    res["forward20_by_trend"] = {k: describe(g.fwd20) for k, g in d.groupby("trend")}
    res["forward20_by_agitation"] = {k: describe(g.fwd20) for k, g in d.groupby("agitation")}
    res["forward1_by_regime_mean"] = {k: float(g.fwd1.mean()) for k, g in d.groupby("regime")}
    res["forward20_all"] = describe(d.fwd20)
    # per coin: in how many coins is the mean next-20-day return in each trend above 0
    pc = d.groupby(["trend", "coin"]).fwd20.mean().unstack(0)
    res["coins_with_mean_fwd20_above0_by_trend"] = {t: [int((pc[t] > 0).sum()), int(pc[t].notna().sum())] for t in pc}
    # by year, falling only (is it one year?)
    f = d[d.trend == "falling"]
    res["falling_fwd20_by_year"] = {int(y): describe(g.fwd20) for y, g in f.groupby(f.day.dt.year)}
    # median per regime with the market's day removed (the same day's mean over coins), to see the coin's own part
    d["mkt20"] = d.groupby("day").fwd20.transform("mean")
    res["forward20_minus_market_by_trend"] = {k: describe(g.fwd20 - g.mkt20) for k, g in d.groupby("trend")}
    # the days a falling label has lasted: does the forward return depend on how long it has held?
    (HERE / "b28_forward.json").write_text(json.dumps(res, indent=1, default=str))
    print(json.dumps({k: res[k] for k in ["coin_days", "unknown_share", "by_cause", "unsettled_stretch_days",
                                          "forward20_by_regime", "forward20_by_trend", "forward20_all",
                                          "coins_with_mean_fwd20_above0_by_trend", "forward20_minus_market_by_trend"]}, indent=1))


if __name__ == "__main__":
    main()
