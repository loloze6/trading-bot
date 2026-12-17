import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "lag"
    MIN_CASES, MIN_DAYS = 300, 100

    def _parse_comp(cell):
        if cell is None or (isinstance(cell, float) and np.isnan(cell)):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                try:
                    import ast
                    d = ast.literal_eval(d)
                except Exception:
                    return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_lag(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_parse_comp).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # Fallback where not recorded: coin 1-day log move minus the market's 1-day log move.
        if raw.isna().any() and "market_return" in df.columns:
            close = pd.to_numeric(df["close"], errors="coerce")
            coin_lr = np.log(close / close.shift(1))
            mret = pd.to_numeric(df["market_return"], errors="coerce")
            mkt_lr = np.log1p(mret)
            recomputed = coin_lr - mkt_lr
            raw = raw.fillna(recomputed)
        return raw

    # ---------- collect ----------
    rows = []
    for coin, wins in bars.items():
        # coin's mean daily return over all its windows
        all_r = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            r_next = close.shift(-1) / close - 1.0  # inside the window only
            all_r.append(r_next.dropna().values)
            per_win.append((w, df, r_next))
        if not per_win:
            continue
        allr = np.concatenate(all_r) if all_r else np.array([])
        coin_mean = float(np.mean(allr)) if len(allr) else np.nan
        for w, df, r_next in per_win:
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_lag(df)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            out = pd.DataFrame({
                "coin": coin, "window": w,
                "day": ts.dt.floor("D"),
                "forecast": fc.values,
                "raw": raw.values,
                "ret": r_next.values,
                "excess": (r_next - coin_mean).values,
            })
            rows.append(out)

    if not rows:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "forecast-weighted mean next-day excess return", "value": None,
                             "statistic": None, "threshold": "t >= +2 confirm, t <= -2 reject (day-clustered t)"},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "No bars in the record.",
            "reading": "none",
        }
    data = pd.concat(rows, ignore_index=True)

    # ---------- situation check ----------
    active = data[data["forecast"].notna() & (data["forecast"] != 0)]
    n_active = len(active)
    if n_active > 0:
        ok = (active["raw"] < 0) & (active["forecast"] > 0)
        agreement = float(ok.sum()) / n_active
    else:
        agreement = None
    passed = agreement is not None and agreement >= 0.90

    reading = ("Cases are all bars with forecast > 0 (horizon 1 bar, so every bar is on the grid), "
               "regime not re-filtered; the coin's mean daily return is over all its windows' next-day returns; "
               "the day-clustered t uses per-day sums of forecast x (excess - weighted mean) with n = days; "
               "the supporting check compares unweighted mean excess above vs below the median positive forecast "
               "(cases equal to the median left out); the plan's 'below 300 cases / 100 days' rule is reported as "
               "'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "forecast-weighted mean next-day excess return", "value": None,
                             "statistic": None, "threshold": "t >= +2 confirm, t <= -2 reject (day-clustered t)"},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where the coin's 1-day "
                           "log move was below the market's (raw lag < 0); agreement %s."
                           % (None if agreement is None else round(agreement, 4))),
            "reading": reading,
        }

    # ---------- main measure ----------
    cases = data[(data["forecast"] > 0) & data["excess"].notna() & data["day"].notna()].copy()
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique())
    counts = {"cases": n_cases, "distinct days": n_days}

    value = None
    tstat = None
    if n_cases > 0 and cases["forecast"].sum() > 0:
        f = cases["forecast"].values
        x = cases["excess"].values
        m = float(np.sum(f * x) / np.sum(f))
        value = m
        cases["u"] = f * (x - m)
        u_d = cases.groupby("day")["u"].sum().values
        W = float(np.sum(f))
        nd = len(u_d)
        if nd > 1:
            var = (nd / (nd - 1.0)) * np.sum(u_d ** 2) / (W ** 2)
            se = float(np.sqrt(var))
            tstat = float(m / se) if se > 0 else None

    # ---------- supporting check ----------
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        med = float(np.median(cases["forecast"].values))
        above = cases.loc[cases["forecast"] > med, "excess"]
        below = cases.loc[cases["forecast"] < med, "excess"]
        if len(above) > 0 and len(below) > 0:
            sup_val = float(above.mean() - below.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {"name": "forecast-weighted mean next-day excess return (forecast > 0)",
            "value": value,
            "statistic": None if tstat is None else {"name": "t of the weighted mean, cases of one day together (n = days)",
                                                     "value": tstat},
            "threshold": "confirm t >= +2 with supporting difference > 0; reject t <= -2"}
    sup = {"name": "mean excess above minus below median positive forecast",
           "value": sup_val, "passed": sup_pass}

    # ---------- decision ----------
    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("Minimum not reached: the plan needs at least 300 cases over at least 100 distinct days "
                   "(%d cases, %d days)." % (n_cases, n_days))
    elif tstat is None:
        status = "inconclusive"
        decided = "The t-statistic could not be computed, so neither the confirm nor the reject rule is met."
    elif tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm: the main measure has t >= +2 and the supporting difference is above 0."
    elif tstat <= -2:
        status = "rejected"
        decided = "Reject: the main measure has t <= -2."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "Inconclusive: t >= +2 but the supporting difference is not above 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive: t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
