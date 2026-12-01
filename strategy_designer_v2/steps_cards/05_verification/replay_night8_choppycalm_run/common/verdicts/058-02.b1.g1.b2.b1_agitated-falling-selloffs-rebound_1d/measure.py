import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"
    MIN_CASES = 100
    MIN_DAYS = 60

    def _raw_from_components(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_series(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_components).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # Where the component is not recorded, recompute it from the prices (inside the window)
        close = pd.to_numeric(df["close"], errors="coerce")
        r1 = close / close.shift(1) - 1.0
        sd = r1.rolling(20, min_periods=20).std()
        recomputed = r1 / sd
        # sign of the raw value equals the sign of the day's return; use the return when the sd is not available
        recomputed = recomputed.where(recomputed.notna(), r1)
        raw = raw.where(raw.notna(), recomputed)
        return raw

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    case_rows = []
    for coin, wins in bars.items():
        all_rets = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            r1 = close / close.shift(1) - 1.0
            all_rets.append(r1.dropna())
            per_win.append(df)
        coin_mean = float(pd.concat(all_rets).mean()) if all_rets and sum(len(x) for x in all_rets) > 0 else np.nan

        for df in per_win:
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _raw_series(df)
            active = fc != 0
            situation = raw < 0  # a fall (down day), expected side: long
            agree = active & situation & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

            close = pd.to_numeric(df["close"], errors="coerce")
            nxt = close.shift(-1) / close - 1.0
            ts = pd.to_datetime(df["timestamp"], utc=True)
            day = ts.dt.floor("D")
            mask = (fc > 0) & nxt.notna()
            for i in np.where(mask.values)[0]:
                case_rows.append((coin, day.iloc[i], float(fc.iloc[i]),
                                  float(nxt.iloc[i]) - coin_mean))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "forecast-weighted mean excess next-day return of bars with forecast > 0"
    threshold = "confirm: positive with t >= 2 and top-minus-bottom third > 0; reject: negative with t <= -2"
    reading = ("The plan's situation is read as a down day (raw scaled return < 0) taken long; the t is the "
               "weighted mean over a day-clustered standard error (forecast-weighted deviations summed per day, "
               "with a G/(G-1) correction); thirds are by sorted forecast, split as evenly as possible, compared on "
               "unweighted mean excess return; the coin's mean daily return is over all its in-window daily returns; "
               "the plan's minimum of 100 cases on 60 days is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None, "active bars": n_active},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are long bars on a down day "
                          "(the plan's fall situation), so the config does not do what the Fidelity says.",
            "reading": reading,
        }

    # ---------- criterion ----------
    if case_rows:
        cases = pd.DataFrame(case_rows, columns=["coin", "day", "f", "x"])
        cases = cases.dropna(subset=["f", "x"])
    else:
        cases = pd.DataFrame(columns=["coin", "day", "f", "x"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    value = None
    t = None
    if n_cases > 0 and cases["f"].sum() > 0:
        f = cases["f"].values.astype(float)
        x = cases["x"].values.astype(float)
        W = f.sum()
        m = float((f * x).sum() / W)
        value = m
        G = n_days
        if G >= 2:
            dev = pd.Series(f * (x - m)).groupby(cases["day"].values).sum().values
            var = (G / (G - 1.0)) * float((dev ** 2).sum()) / (W ** 2)
            se = np.sqrt(var)
            t = float(m / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases >= 3:
        srt = cases.sort_values(["f", "day", "coin"], kind="mergesort").reset_index(drop=True)
        parts = np.array_split(np.arange(len(srt)), 3)
        bottom = srt.loc[parts[0], "x"].mean()
        top = srt.loc[parts[2], "x"].mean()
        sup_val = float(top - bottom)
        sup_pass = bool(sup_val > 0)

    counts = {"cases": n_cases, "distinct days": n_days}
    stat = {"name": "t of the weighted mean, cases of one day pooled", "value": t} if t is not None else None
    main = {"name": main_name, "value": value, "statistic": stat, "threshold": threshold}
    sup = {"name": "top third minus bottom third by forecast, mean excess next-day return",
           "value": sup_val, "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("The plan's minimum of 100 cases on at least 60 distinct days is not reached "
                   "(%d cases on %d days)." % (n_cases, n_days))
    elif t is None or value is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = ("The weighted mean excess return is positive with t >= 2 and the top third "
                       "beats the bottom third (confirm rule).")
        else:
            status = "inconclusive"
            decided = ("The weighted mean excess return is positive with t >= 2 but the supporting check "
                       "fails (top minus bottom <= 0), which the plan calls inconclusive.")
    elif value < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean excess return is negative with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
