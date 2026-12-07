"""F9: the forecast of 074-01 and 092-01 on the bars they speak, rebuilt from their components' raw values under four
ways of putting a component on the forecast scale (standardise, window 60, min_periods 20, cap 20):
  as_is      the config's own target (074 run_depth 2.5, ret20 10; 092 run_len 1), over every past bar (today);
  target10   target 10 over every past bar (the literal standard);
  nonzero10  target 10 over the past bars where the component is not 0;
  speaking10 target 10 over the past bars where the strategy speaks (its regime on and the component not 0).
Checked first: as_is rebuilt against the record's own forecast.

  VENV_PYTHON rules.py SCRATCH_DIR       (074's raw values: the bars of rerun.py's 074_as_is; 092's: rebuilt from the
                                          4h closes, the component's own formula)          writes rules.json here
Why this cannot leak: every mean is over values strictly before the bar, as the engine's standardise.
"""
import json, sys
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


def series_074(scratch):
    parts = []
    for f in (scratch / "074_as_is" / I074).glob("*/w*/bars.csv.gz"):
        d = pd.read_csv(f, usecols=["timestamp", "regime", "forecast", "debug_info.components.run_depth.last_history_value",
                                    "debug_info.components.ret20.last_history_value"])
        parts.append(d.assign(coin=f.parts[-3], window=f.parent.name))
    d = pd.concat(parts).rename(columns=lambda c: c.split(".")[-2] if c.startswith("debug") else c)
    return d.sort_values(["coin", "timestamp"]).drop_duplicates(["coin", "timestamp"])


def rules_074(d):
    res, check = {}, []
    for coin, g in d.groupby("coin"):
        on = (g.regime == "trending").to_numpy()
        r1, r2 = g.run_depth.to_numpy(float), g.ret20.to_numpy(float)
        rows = {}
        for rule, (t1, k1, k2) in {"as_is": (2.5, None, None), "target10": (10, None, None),
                                   "nonzero10": (10, r1 != 0, r2 != 0),
                                   "speaking10": (10, on & (r1 != 0), on & (r2 != 0))}.items():
            k1 = np.ones(len(r1), bool) if k1 is None else k1
            k2 = np.ones(len(r2), bool) if k2 is None else k2
            c1 = np.minimum(0, -scaled(r1, k1, t1)); c2 = np.minimum(0, scaled(r2, k2, 10))
            rows[rule] = np.where(on, np.clip((c1 + c2) / 2, -CAP, CAP), 0.0)
            rows[rule + "_run_depth"] = np.where(on, c1, 0.0)
        res[coin] = pd.DataFrame(rows, index=g.timestamp)
        check.append(pd.DataFrame({"rebuilt": rows["as_is"], "record": g.forecast.to_numpy(float),
                                   "n": np.arange(len(g))}))
    return res, pd.concat(check)


def rules_092(rec):
    cb = pd.read_csv(rec / "chart_bars.csv.gz", usecols=["coin", "timestamp", "forecast"])
    res, check = {}, []
    for coin, g in cb.groupby("coin"):
        c = pd.read_csv(DATA / f"kraken_{coin}_4h.csv", usecols=["timestamp", "close"]).drop_duplicates("timestamp")
        c = c.sort_values("timestamp").reset_index(drop=True)
        x = c.close.to_numpy(float); up = np.r_[False, x[1:] > x[:-1]]; down = np.r_[False, x[1:] < x[:-1]]
        run = np.zeros(len(x)); n = 0
        for t in range(len(x)):
            run[t] = min(n, 30) if down[t] else 0.0     # the run of rises ending at t-1, read on a falling bar
            n = n + 1 if up[t] else 0
        on = run >= 5
        rows = {r: np.where(on, scaled(run, k, t), 0.0) for r, (t, k) in {
            "as_is": (1, np.ones(len(run), bool)), "target10": (10, np.ones(len(run), bool)),
            "nonzero10": (10, run != 0), "speaking10": (10, on)}.items()}
        f = pd.DataFrame(rows, index=pd.to_datetime(c.timestamp, format="ISO8601", utc=True))
        ts = pd.to_datetime(g.timestamp, format="ISO8601", utc=True)
        f = f.reindex(ts)                                   # the record's bars only (its coins and windows)
        res[coin] = f
        check.append(pd.DataFrame({"rebuilt": f.as_is.to_numpy(), "record": g.forecast.to_numpy(float), "n": 999}))
    return res, pd.concat(check)


if __name__ == "__main__":
    scratch = Path(sys.argv[1]).resolve()
    out = {}
    for i, (res, chk) in {I074: rules_074(series_074(scratch)), I092: rules_092(REC[I092])}.items():
        allf = pd.concat(res.values())
        chk = chk[chk.n >= W + MP].dropna()                  # 074: past the bars file's own warm-up
        out[i] = {"check_as_is_vs_record": {"bars": len(chk), "max_abs_diff": round(float((chk.rebuilt - chk.record).abs().max()), 3),
                                            "share_equal_0.01": round(float(((chk.rebuilt - chk.record).abs() < 0.011).mean()), 4)},
                  **{r: stats(allf[r].fillna(0).to_numpy()) for r in allf.columns}}
    (HERE / "rules.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
