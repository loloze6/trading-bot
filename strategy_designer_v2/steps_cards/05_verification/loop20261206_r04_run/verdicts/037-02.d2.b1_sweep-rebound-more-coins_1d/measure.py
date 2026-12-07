import numpy as np
import pandas as pd


def measure(bars):
    FC = "forecast"
    RAW = "debug_info.components.fall_range_excess.last_history_value"

    # ---------- 1. Situation check (fidelity): a one-day fall with range beyond the fall, long side ----------
    n_active = 0
    n_agree = 0
    case_rows = []          # (coin, day, forecast, next-day return)
    coin_rets = {}          # coin -> list of all next-day returns over all windows

    for coin, wins in bars.items():
        all_r = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").astype(float)
            high = pd.to_numeric(d["high"], errors="coerce").astype(float)
            low = pd.to_numeric(d["low"], errors="coerce").astype(float)
            f = pd.to_numeric(d[FC], errors="coerce").astype(float) if FC in d.columns else pd.Series(np.nan, index=d.index)
            raw = pd.to_numeric(d[RAW], errors="coerce").astype(float) if RAW in d.columns else pd.Series(np.nan, index=d.index)
            prev = close.shift(1)

            # raw value recomputed from prices where not recorded (needs the prior close in this window)
            fall = (prev - close) / prev * 100.0
            rng = (high - low) / prev * 100.0
            recomputed = np.where((fall > 0) & (rng > fall), fall * (rng - fall), 0.0)
            recomputed = pd.Series(recomputed, index=d.index).where(prev.notna())
            raw_use = raw.where(raw.notna(), recomputed)

            is_fall = (close < prev)
            # situation: component positive (a fall with range beyond it); also a closing fall where the prior close exists
            situation = (raw_use > 0) & (is_fall | prev.isna())

            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (f > 0)).sum())

            # next-day return inside the window
            nxt = close.shift(-1) / close - 1.0
            all_r.extend(nxt.dropna().tolist())

            tr = d["regime_trend"].astype(str) if "regime_trend" in d.columns else pd.Series("", index=d.index)
            ag = d["regime_agitation"].astype(str) if "regime_agitation" in d.columns else pd.Series("", index=d.index)
            in_reg = (tr == "falling") & (ag == "agitated")
            days = pd.to_datetime(d["timestamp"], utc=True).dt.floor("D")
            sel = in_reg & (f > 0) & nxt.notna()
            for i in np.where(sel.values)[0]:
                case_rows.append((coin, days.iloc[i], float(f.iloc[i]), float(nxt.iloc[i])))
        coin_rets[coin] = all_r

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    reading = ("Situation = bars whose raw FallTimesRangeExcess value (recomputed from prices where not recorded) is > 0 on a closing fall, expected side long; "
               "minimum counts read as both 'at least 30 cases' and 'at least 20 distinct days' being required, a shortfall in either giving 'not observable'; "
               "the median split puts cases with forecast > median in the upper half and <= median in the lower half (unweighted means); "
               "the day-clustered t sums each day's weighted deviations from the weighted mean, with a G/(G-1) small-sample factor.")

    main_name = "forecast-weighted mean next-day excess return (vs coin's all-window mean daily return)"
    thr = "confirm: > 0 with t >= 2 and upper half beats lower half; reject: < 0 with t <= -2"

    if n_active == 0 or not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("No active bars in the record: the config never takes the plan's long position on a one-day fall with excess range."
                           if n_active == 0 else
                           f"Only {agreement:.1%} of active bars are long bars of a one-day fall with range beyond the fall (needs >= 90%)."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    coin_mean = {c: (float(np.mean(r)) if len(r) else np.nan) for c, r in coin_rets.items()}
    cases = pd.DataFrame(case_rows, columns=["coin", "day", "f", "r"])
    if len(cases):
        cases["x"] = cases["r"] - cases["coin"].map(coin_mean)
        cases = cases.dropna(subset=["x", "f"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    value = None
    t = None
    if n_cases > 0:
        W = cases["f"].sum()
        m = float((cases["f"] * cases["x"]).sum() / W)
        value = m
        dev = cases["f"] * (cases["x"] - m)
        per_day = dev.groupby(cases["day"]).sum()
        G = len(per_day)
        if G > 1:
            var = (per_day ** 2).sum() * G / (G - 1) / (W ** 2)
            se = float(np.sqrt(var))
            t = float(m / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        med = cases["f"].median()
        up = cases.loc[cases["f"] > med, "x"]
        lo = cases.loc[cases["f"] <= med, "x"]
        if len(up) and len(lo):
            sup_val = float(up.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {"name": main_name, "value": value,
            "statistic": ({"name": "t of the weighted mean, cases of one day summed", "value": t} if t is not None else None),
            "threshold": thr}
    supp = {"name": "mean excess return, upper-half minus lower-half forecast", "value": sup_val, "passed": sup_pass}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = f"Minimum counts not reached: {n_cases} cases (need 30) on {n_days} distinct days (need 20)."
    elif t is None:
        status = "inconclusive"
        decided = "The t-statistic could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The forecast-weighted mean excess return is above 0 with t >= 2 and the upper half beats the lower half."
    elif value < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess return is below 0 with t <= -2."
    elif value > 0 and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the upper half does not beat the lower half."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, meeting neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
