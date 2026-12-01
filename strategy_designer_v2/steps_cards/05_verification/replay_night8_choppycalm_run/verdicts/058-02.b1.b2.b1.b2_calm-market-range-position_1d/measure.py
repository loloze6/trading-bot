import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "range_pos"

    def _num(x):
        try:
            v = float(x)
            return v if np.isfinite(v) else np.nan
        except Exception:
            return np.nan

    def _comp_raw(df):
        col = f"debug_info.components.{COMP}.last_history_value"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" not in df.columns:
            return out
        vals = []
        for v in df["debug_info.components"].values:
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            r = np.nan
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, dict):
                    r = _num(c.get("last_history_value"))
            vals.append(r)
        return pd.Series(vals, index=df.index, dtype=float)

    def _prep(df):
        df = df.copy().reset_index(drop=True)
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        for c in ["open", "high", "low", "close", "forecast", "postRebalance_current_allocation"]:
            if c in df.columns:
                df[c] = pd.to_numeric(df[c], errors="coerce")
        df["day"] = df["timestamp"].dt.floor("D")
        return df

    # ---------------- situation check ----------------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df0 in wins.items():
            if df0 is None or len(df0) == 0:
                continue
            df = _prep(df0)
            prepared[coin][w] = df
            raw = _comp_raw(df)
            hh = df["high"].rolling(20, min_periods=20).max()
            ll = df["low"].rolling(20, min_periods=20).min()
            half = (hh - ll) / 2.0
            pos_px = (df["close"] - (hh + ll) / 2.0) / half.replace(0, np.nan)
            pos = raw.where(raw.notna(), pos_px)
            f = df["forecast"]
            act = f.notna() & (f != 0)
            n_active += int(act.sum())
            agree = act & pos.notna() & (np.sign(pos) == np.sign(f)) & (pos != 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    main_name = "clustered-by-day t of the slope of 5-bar excess return on the recorded forecast"
    thr = "slope t >= +2 (with timing part > 0) confirms; slope t <= -2 rejects"
    reading = ("Expected side taken as the sign of the close's range position (long above the 20-day midpoint, short below), "
               "from last_history_value or recomputed from prices; in-profile means regime_agitation == 'calm'; all in-profile "
               "grid bars enter the regression, forecast 0 included; the coin's mean 5-bar return is over the non-overlapping "
               "grid of all its windows; the slope's t uses day-clustered standard errors; the timing part uses calm coin-days only; "
               "the plan's minimum counts not reached gives 'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast have the forecast's sign equal to the side of the "
                           "close within its 20-day range (long above the midpoint, short below)."),
            "reading": reading,
        }

    # ---------------- main measure ----------------
    rows = []
    daily_rows = []
    for coin, wins in prepared.items():
        grid_rets = []
        daily_rets = []
        for w, df in wins.items():
            c = df["close"].values
            n = len(df)
            for i in range(0, n - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1)
            r1 = df["close"].shift(-1) / df["close"] - 1
            daily_rets.extend([x for x in r1.values if np.isfinite(x)])
        if not grid_rets:
            continue
        mean5 = float(np.mean(grid_rets))
        mean1 = float(np.mean(daily_rets)) if daily_rets else np.nan
        for w, df in wins.items():
            c = df["close"].values
            n = len(df)
            calm = (df["regime_agitation"].astype(str) == "calm").values
            f = df["forecast"].values
            for i in range(0, n, H):
                if i + H >= n or not calm[i]:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0 and np.isfinite(f[i])):
                    continue
                rows.append((df["day"].iloc[i], float(f[i]), c[i + H] / c[i] - 1 - mean5))
            alloc = df["postRebalance_current_allocation"].values
            for i in range(n - 1):
                if not calm[i]:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + 1]) and c[i] > 0 and np.isfinite(alloc[i])):
                    continue
                r = c[i + 1] / c[i] - 1
                daily_rows.append((df["day"].iloc[i], alloc[i] * r, alloc[i] * mean1 if np.isfinite(mean1) else np.nan))

    cases = pd.DataFrame(rows, columns=["day", "f", "y"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    slope = None
    tstat = None
    if n_cases >= 3 and n_days >= 2 and cases["f"].std() > 0:
        X = np.column_stack([np.ones(n_cases), cases["f"].values])
        y = cases["y"].values
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in cases.groupby("day").indices.items():
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
        G = n_days
        k = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k))
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    # ---------------- supporting check ----------------
    timing = None
    if daily_rows:
        d = pd.DataFrame(daily_rows, columns=["day", "gain", "mkt"]).dropna()
        if len(d):
            g = d.groupby("day")[["gain", "mkt"]].mean()
            timing = float(g["gain"].mean() - g["mkt"].mean())
    sup_pass = None if timing is None else bool(timing > 0)

    counts = {"non-overlapping in-profile cases": n_cases, "distinct days": n_days}

    if n_cases < 200 or n_days < 100:
        status = "not observable"
        decided = ("The plan's minimum of 200 non-overlapping in-profile cases on at least 100 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is +2 or more and the timing part is above 0 (confirm rule)."
    elif tstat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less (reject rule)."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "The slope's t is +2 or more but the timing part is 0 or below (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": None if tstat is None else {"name": "OLS slope t, day-clustered", "value": tstat},
                         "threshold": thr},
        "supporting_check": {"name": "book's mean daily return before costs minus its gain from the market's rise (timing part)",
                             "value": timing, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
