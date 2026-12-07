"""F9: the forecast of 074-01 and 092-01 on the bars they speak, rebuilt from their components' raw values under four
ways of putting a component on the forecast scale (standardise, window 60, min_periods 20, cap 20):
  as_is      the config's own target (074 run_depth 2.5, ret20 10; 092 run_len 1), over every past bar (today);
  target10   target 10 over every past bar (the literal standard);
  nonzero10  target 10 over the past bars where the component is not 0;
  speaking10 target 10 over the past bars where the strategy speaks (its regime on and the component not 0).
Checked first: as_is rebuilt against the record's own forecast.

  VENV_PYTHON rules.py        (the raw values rebuilt from the coins' closes, the components' own formulas in
                               trading-bot/strategies/strategy_components.py)            writes rules.json here
Why this cannot leak: every mean is over values strictly before the bar, as the engine's standardise.
"""
import json
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
DATA = STEPS.parents[1] / "trading-bot" / "local_data"
W, MP, CAP = 60, 20, 20.0
I074 = "074-01.b1.d2_run-break-fade-steep-slide_1d"
I092 = "092-01.e1.e1.e1_long-run-pause-continues_4h"
REC = {I074: STEPS / "04_backtest/night9_fallcalmfade_run/common/backtests" / I074,
       I092: STEPS / "04_backtest/night11_riserun_run/common/backtests" / I092}


def scaled(raw, keep, target):
    """target x raw / mean |raw| over the last W kept values before the bar, capped; 0 before MP kept values."""
    out = np.zeros(len(raw)); past = []
    for t, (v, k) in enumerate(zip(raw, keep)):
        if len(past) >= MP:
            m = np.mean(np.abs(past[-W:]))
            out[t] = 0.0 if m <= 1e-10 or not np.isfinite(v) else float(np.clip(target * v / m, -CAP, CAP))
        if k and np.isfinite(v):
            past.append(v)
    return out


def stats(f):
    a = np.abs(f[np.abs(f) > 1e-9])
    return {"bars": int(len(a)), "mean_abs": round(float(a.mean()), 2), "p10": round(float(np.quantile(a, .1)), 2),
            "p50": round(float(np.quantile(a, .5)), 2), "p90": round(float(np.quantile(a, .9)), 2),
            "share_at_cap": round(float((a >= CAP - 0.005).mean()), 3)}


def closes(coin, bar):
    c = pd.read_csv(DATA / f"kraken_{coin}_{bar}.csv", usecols=["timestamp", "close"]).drop_duplicates("timestamp")
    c = c.sort_values("timestamp").reset_index(drop=True)
    return pd.to_datetime(c.timestamp, format="ISO8601", utc=True), c.close.to_numpy(float)


def run_before(x, side):
    """The run (bars moving to `side`, up to 30) that bar t breaks, 0 when bar t does not break it; its length n."""
    mv = np.r_[False, x[1:] > x[:-1]] if side == "up" else np.r_[False, x[1:] < x[:-1]]
    br = np.r_[False, x[1:] < x[:-1]] if side == "up" else np.r_[False, x[1:] > x[:-1]]
    n_out = np.zeros(len(x), int); n = 0
    for t in range(len(x)):
        n_out[t] = min(n, 30) if br[t] else 0
        n = n + 1 if mv[t] else 0
    return n_out


def raw_074(x):
    """The components of 074-01 (strategy_components.py): run_depth = the down run's loss / std of the 30 daily
    returns ending at t-1; ret20, trend60 = the 20- and 60-bar return in percent; bounce = the down run's length."""
    n = run_before(x, "down")
    r = np.r_[np.nan, x[1:] / x[:-1] - 1]
    sd = pd.Series(r).shift(1).rolling(30).std().to_numpy()
    idx = np.arange(len(x))
    start = x[np.clip(idx - 1 - n, 0, None)]
    loss = np.where(n > 0, (start - np.r_[np.nan, x[:-1]]) / start, 0.0)
    depth = np.where((n > 0) & (sd > 0), loss / np.where(sd > 0, sd, 1), 0.0)
    pct = lambda k: np.r_[[np.nan] * k, (x[k:] - x[:-k]) / x[:-k] * 100]
    return depth, pct(20), (n >= 2) & (pct(60) < -10)


def rules_074(rec):
    cb = pd.read_csv(rec / "chart_bars.csv.gz", usecols=["coin", "timestamp", "forecast"])
    res, check = {}, []
    for coin, g in cb.groupby("coin"):
        ts, x = closes(coin, "1d")
        r1, r2, on = raw_074(x)
        r1, r2 = np.nan_to_num(r1), r2
        rows = {}
        for rule, (t1, k1, k2) in {"as_is": (2.5, None, None), "target10": (10, None, None),
                                   "nonzero10": (10, r1 != 0, r2 != 0),
                                   "speaking10": (10, on & (r1 != 0), on & (r2 != 0))}.items():
            k1 = np.ones(len(r1), bool) if k1 is None else k1
            k2 = np.ones(len(r2), bool) if k2 is None else k2
            c1 = np.minimum(0, -scaled(r1, k1, t1)); c2 = np.minimum(0, scaled(r2, k2, 10))
            rows[rule] = np.where(on, np.clip((c1 + c2) / 2, -CAP, CAP), 0.0)
        f = pd.DataFrame(rows, index=ts).reindex(pd.to_datetime(g.timestamp, format="ISO8601", utc=True))
        res[coin] = f
        check.append(pd.DataFrame({"rebuilt": f.as_is.to_numpy(), "record": g.forecast.to_numpy(float)}))
    return res, pd.concat(check)


def rules_092(rec):
    cb = pd.read_csv(rec / "chart_bars.csv.gz", usecols=["coin", "timestamp", "forecast"])
    res, check = {}, []
    for coin, g in cb.groupby("coin"):
        ts, x = closes(coin, "4h")
        run = run_before(x, "up").astype(float)            # run_len and the regime's uprun: the same component
        on = run >= 5
        rows = {r: np.where(on, scaled(run, k, t), 0.0) for r, (t, k) in {
            "as_is": (1, np.ones(len(run), bool)), "target10": (10, np.ones(len(run), bool)),
            "nonzero10": (10, run != 0), "speaking10": (10, on)}.items()}
        f = pd.DataFrame(rows, index=ts).reindex(pd.to_datetime(g.timestamp, format="ISO8601", utc=True))
        res[coin] = f
        check.append(pd.DataFrame({"rebuilt": f.as_is.to_numpy(), "record": g.forecast.to_numpy(float)}))
    return res, pd.concat(check)


if __name__ == "__main__":
    out = {}
    for i, (res, chk) in {I074: rules_074(REC[I074]), I092: rules_092(REC[I092])}.items():
        allf = pd.concat(res.values())
        chk = chk.dropna()
        out[i] = {"check_as_is_vs_record": {"bars": len(chk), "max_abs_diff": round(float((chk.rebuilt - chk.record).abs().max()), 3),
                                            "share_equal_0.01": round(float(((chk.rebuilt - chk.record).abs() < 0.011).mean()), 4)},
                  **{r: stats(allf[r].fillna(0).to_numpy()) for r in allf.columns}}
    (HERE / "rules.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
