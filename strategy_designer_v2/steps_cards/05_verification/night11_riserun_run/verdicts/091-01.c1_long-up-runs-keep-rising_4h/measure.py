import numpy as np
import pandas as pd


def measure(bars):
    H = 18
    BAND = 2.0
    RUN_COL = "debug_info.components.run.last_history_value"
    FALL_COL = "debug_info.components.fall.last_history_value"

    def _ts(s):
        s = pd.Series(s)
        if np.issubdtype(s.dtype, np.number):
            unit = "ms" if s.dropna().abs().median() > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = df["close"].astype(float).reset_index(drop=True)
            fc = df["forecast"].astype(float).fillna(0.0).reset_index(drop=True)

            # recomputed up-run count before a down close (within the window only)
            up = (close > close.shift(1)).to_numpy()
            down = (close < close.shift(1)).to_numpy()
            run_re = np.full(len(close), np.nan)
            cnt = 0
            known = False
            for i in range(len(close)):
                if i == 0:
                    cnt, known = 0, False
                    continue
                if down[i]:
                    run_re[i] = min(cnt, 30) if (known or cnt > 0) else np.nan
                elif not up[i]:
                    run_re[i] = 0.0
                if up[i]:
                    cnt += 1
                else:
                    cnt = 0
                    known = True
            if RUN_COL in df.columns:
                rec = pd.to_numeric(df[RUN_COL], errors="coerce").reset_index(drop=True)
                run_v = rec.where(rec.notna(), pd.Series(run_re))
            else:
                run_v = pd.Series(run_re)

            fall_re = 100.0 * (close / close.shift(360) - 1.0)
            if FALL_COL in df.columns:
                recf = pd.to_numeric(df[FALL_COL], errors="coerce").reset_index(drop=True)
                fall_v = recf.where(recf.notna(), fall_re)
            else:
                fall_v = fall_re

            situation = (run_v >= 1) & (fall_v < -10)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    if n_active == 0:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": 0.0, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": 0},
            "decided_by": "The plan expects long bets on the down bar ending an up run in a falling market, "
                          "but the config caps every component at 0 (short only), so the forecast is never "
                          "non-zero and no long bet on the plan's situation is ever taken.",
            "reading": "With no active bar the agreement is taken as 0, so the test does not match its plan.",
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90 % of the active bars are long bets on a down bar ending an up run "
                          "with the 360-bar return below -10 %, as the plan's situation requires.",
            "reading": "Falling market read as the config's profile (360-bar return below -10 %); "
                       "the run read from the recorded component or recomputed from closes.",
        }

    # ---------- 2. criterion ----------
    # normal drift per coin: non-overlapping 18-bar returns on all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = df["close"].astype(float).to_numpy()
            for p in range(0, len(c) - H, H):
                if c[p] > 0 and np.isfinite(c[p]) and np.isfinite(c[p + H]):
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            c = df["close"].astype(float).to_numpy()
            f = df["forecast"].astype(float).fillna(0.0).to_numpy()
            ts = _ts(df["timestamp"]).reset_index(drop=True)
            base = 0.0
            used_cells = set()
            for i in range(len(f)):
                fi = f[i]
                if fi <= 0:
                    base = 0.0
                    continue
                if fi - base >= BAND:
                    base = fi
                    cell = i // H
                    if cell in used_cells:
                        continue
                    used_cells.add(cell)
                    if i + H < len(c) and c[i] > 0 and np.isfinite(c[i + H]) and np.isfinite(drift[coin]):
                        r = c[i + H] / c[i] - 1.0
                        cases.append({"u": r - drift[coin], "f": fi,
                                      "day": ts.iloc[i].strftime("%Y-%m-%d")})
                else:
                    base = min(base, fi)

    n_cases = len(cases)
    days = sorted(set(x["day"] for x in cases))
    n_days = len(days)

    mean_u = None
    t = None
    if n_cases > 0:
        u = np.array([x["u"] for x in cases])
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u).groupby([x["day"] for x in cases]).sum().to_numpy()
        D = len(dev)
        if D > 1:
            var = (D / (D - 1)) * np.sum(dev ** 2) / n_cases ** 2
            se = np.sqrt(var)
            t = float(mean_u / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        fv = np.array([x["f"] for x in cases])
        u = np.array([x["u"] for x in cases])
        med = np.median(fv)
        hi, lo = u[fv > med], u[fv < med]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"cases": int(n_cases), "distinct days with cases": int(n_days)}
    main = {
        "name": "mean unusual 18-bar move of the long bets",
        "value": mean_u,
        "statistic": {"name": "t of the mean, cases clustered by day", "value": t} if t is not None else None,
        "threshold": "above 0 with t >= 2 to confirm; below 0 with t <= -2 to reject",
    }
    sup = {"name": "mean unusual move above minus below the median forecast",
           "value": sup_val, "passed": sup_pass}
    reading = ("A bet is a rise of the long forecast of at least 2 points from its lowest level since the last bet "
               "(reset to 0 when flat), first bet per 18-bar cell of each window; cases at the median forecast are "
               "left out of the supporting check; the day-clustered t uses a D/(D-1) correction; the plan's "
               "fewer-than-30-days rule is applied as a minimum count (not observable).")

    if n_days < 30 or t is None:
        status = "not observable"
        decided = "Fewer than 30 distinct days with cases (the plan's minimum), so the data cannot show the idea."
    elif mean_u > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean unusual move is above 0 with t >= 2 and the supporting check passes."
    elif mean_u < 0 and t <= -2:
        status = "rejected"
        decided = "The mean unusual move is below 0 with t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or its sign disagrees with the mean), meeting neither rule."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
