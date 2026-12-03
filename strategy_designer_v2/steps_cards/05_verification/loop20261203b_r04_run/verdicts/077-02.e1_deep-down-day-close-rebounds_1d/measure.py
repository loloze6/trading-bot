import json
import math

import numpy as np
import pandas as pd


def measure(bars):
    COMP = "depth"

    def _to_dict(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def _depth_raw(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].values):
                d = _to_dict(v)
                if not d:
                    continue
                c = d.get(COMP)
                if isinstance(c, str):
                    c = _to_dict(c)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        x = float(x)
                        if math.isfinite(x):
                            out[i] = x
                    except Exception:
                        pass
        return pd.Series(out, index=df.index)

    def _dates(ts):
        if pd.api.types.is_numeric_dtype(ts):
            mx = float(pd.Series(ts).abs().max()) if len(ts) else 0.0
            unit = "ms" if mx > 1e11 else "s"
            t = pd.to_datetime(ts, unit=unit, utc=True)
        else:
            t = pd.to_datetime(ts, utc=True)
        return t.dt.strftime("%Y-%m-%d")

    # ---------- 1. situation check and case collection ----------
    n_active = 0
    n_agree = 0
    case_rows = []  # (date, forecast, excess, position)

    for coin, wins in bars.items():
        # coin mean daily return over all windows (within-window returns only)
        all_rets = []
        prepared = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            nxt = close.shift(-1) / close - 1.0
            prev_move = close / close.shift(1) - 1.0
            all_rets.append(nxt.dropna().values)
            prepared[w] = (df, close, nxt, prev_move)
        if all_rets:
            cat = np.concatenate(all_rets)
            coin_mean = float(np.mean(cat)) if cat.size else np.nan
        else:
            coin_mean = np.nan

        for w, (df, close, nxt, prev_move) in prepared.items():
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            pos = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce")
            raw = _depth_raw(df)
            dates = _dates(df["timestamp"])

            active = fc != 0
            # bars whose down-close cannot be read (first row of a window) are left out of the check
            checkable = active & prev_move.notna()
            down = prev_move < 0
            depth_ok = raw.notna() & (raw <= 0)
            situ_side = down & depth_ok & (fc > 0)
            n_active += int(checkable.sum())
            n_agree += int((checkable & situ_side).sum())

            sel = (fc > 0) & nxt.notna() & np.isfinite(coin_mean)
            for i in np.where(sel.values)[0]:
                case_rows.append((dates.iloc[i], float(fc.iloc[i]),
                                  float(nxt.iloc[i] - coin_mean),
                                  float(pos.iloc[i]) if pd.notna(pos.iloc[i]) else np.nan))

    reading_base = ("The situation is a down close (close below the previous close in the same window, first rows of "
                    "windows left out of the check) with a recorded depth value at or below 0 and a positive forecast; "
                    "cases are all bars with forecast > 0 and a next close in the same window; the slope is OLS with an "
                    "intercept, its t from day-clustered standard errors (CR1 small-sample factor); the minimum of 100 "
                    "cases over 50 days is read as cases with forecast > 0 and distinct UTC dates.")

    main_name = "slope of next-day excess return on the forecast (forecast > 0 bars)"
    thr = "confirm: slope > 0 with t >= 2 and supporting mean > 0; reject: slope < 0 with t <= -2"
    sup_name = "mean of position x next-day excess return on the same bars"

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": {"cases": 0, "days": 0},
            "decided_by": "No active bar in the record: the minimum of 100 cases over 50 days is not reached.",
            "reading": reading_base,
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": None, "days": None},
            "decided_by": ("Only %.1f%% of active bars are long positions on down closes below the 20-day high, "
                           "against the plan's situation (down close, graded depth, long)." % (100 * agreement)),
            "reading": reading_base,
        }

    # ---------- 2. criterion ----------
    cases = pd.DataFrame(case_rows, columns=["date", "f", "y", "pos"])
    n_cases = int(len(cases))
    n_days = int(cases["date"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "days": n_days}

    slope = None
    t_val = None
    if n_cases >= 3 and cases["f"].nunique() > 1:
        X = np.column_stack([np.ones(n_cases), cases["f"].values])
        y = cases["y"].values
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        resid = y - X @ beta
        meat = np.zeros((2, 2))
        groups = cases["date"].values
        for g in np.unique(groups):
            m = groups == g
            s = X[m].T @ resid[m]
            meat += np.outer(s, s)
        G = len(np.unique(groups))
        k = 2
        if G > 1 and n_cases > k:
            c = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k))
        else:
            c = 1.0
        V = c * XtX_inv @ meat @ XtX_inv
        se = math.sqrt(V[1, 1]) if V[1, 1] > 0 else float("nan")
        slope = float(beta[1])
        t_val = float(slope / se) if se and math.isfinite(se) and se > 0 else None

    pv = cases.dropna(subset=["pos"])
    sup_val = float((pv["pos"] * pv["y"]).mean()) if len(pv) else None
    sup_pass = (sup_val is not None) and (sup_val > 0)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "t (day-clustered)", "value": t_val} if t_val is not None else None),
            "threshold": thr}
    supp = {"name": sup_name, "value": sup_val, "passed": bool(sup_pass) if sup_val is not None else None}

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = ("The minimum of 100 cases spread over at least 50 days is not reached (%d cases, %d days)."
                   % (n_cases, n_days))
    elif slope is None or t_val is None:
        status = "inconclusive"
        decided = "The slope or its t cannot be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the supporting check's mean is above 0."
    elif slope > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the supporting check's mean is not above 0."
    elif slope < 0 and t_val <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
