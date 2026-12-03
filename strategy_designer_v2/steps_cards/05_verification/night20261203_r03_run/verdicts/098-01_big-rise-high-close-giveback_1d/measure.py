import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    LHV = "debug_info.components.stretch.last_history_value"

    # ---------- 1. Situation check: an up day (raw stretch > 0), short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if LHV in df.columns:
                raw = pd.to_numeric(df[LHV], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # fallback where the raw value is missing: an up day from prices
            up_price = close > close.shift(1)
            situation = np.where(raw.notna(), raw > 0, up_price.fillna(False))
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & pd.Series(situation, index=df.index).astype(bool) & (fc < 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = (agreement is not None) and (agreement >= 0.90)

    main_name = "mean per-case short gain: -(2-bar return - drift) x (-forecast/10), day-clustered t"
    threshold = "confirm: t >= 2 and supporting check passes; reject: t <= -2; at least 30 independent cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars: the forecast is never non-zero." if agreement is None else
                           "Fewer than 90% of the bars with a non-zero forecast are up days (raw stretch > 0) "
                           "with a short forecast, as the Fidelity's situation and side require."),
            "reading": "The situation is an up day (raw FallCloseLocation value > 0, or close above the previous close where it is missing) on the short side; the regime is not part of this check.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    coin_rows.append({"coin": coin, "day": ts.iloc[i].floor("D"), "ret": r, "fc": fc[i]})
        if not coin_grid_rets:
            continue
        drift = float(np.mean(coin_grid_rets))
        for rw in coin_rows:
            rw["excess"] = rw["ret"] - drift
            size = -rw["fc"] / 10.0
            rw["gain"] = -rw["excess"] * size  # a short's gain: positive when the coin falls beyond drift
            rows.append(rw)

    n_cases = len(rows)
    if n_cases > 0:
        cdf = pd.DataFrame(rows)
        n_days = int(cdf["day"].nunique())
    else:
        cdf = None
        n_days = 0

    counts = {"independent cases (days)": n_days, "cases (coin-bars on the 2-bar grid)": n_cases}
    reading = ("Cases are the 2-bar-grid bars with forecast < 0 (the forecast alone selects the rising-calm days); "
               "the per-case gain is the short's gain -(return - drift) x (-forecast/10) so a fall scores positive as the reject rule implies; "
               "the drift is the coin's mean grid 2-bar return over all its windows; the t sums deviations per UTC day; "
               "the 30 independent cases are counted as distinct days; the top third is the floor(n/3) (at least 1) cases with largest -forecast; "
               "a minimum count not reached is 'not observable'.")

    mean_gain = None
    t_val = None
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        g = cdf["gain"].values
        mean_gain = float(np.mean(g))
        dev_day = (cdf.assign(dev=g - mean_gain).groupby("day")["dev"].sum().values)
        D = len(dev_day)
        if D > 1:
            se = np.sqrt(np.sum(dev_day ** 2) * D / (D - 1)) / n_cases
            t_val = float(mean_gain / se) if se > 0 else None
        k = max(1, n_cases // 3)
        top = cdf.assign(size=-cdf["fc"]).sort_values("size", ascending=False, kind="mergesort").head(k)
        sup_val = float(top["excess"].mean())
        sup_pass = bool(sup_val < 0)

    main = {"name": main_name, "value": mean_gain,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_val}
                          if t_val is not None else None),
            "threshold": threshold}
    support = {"name": "mean 2-bar return minus drift, top third by -forecast", "value": sup_val, "passed": sup_pass}

    if n_days < 30:
        status = "not observable"
        decided = f"Fewer than 30 independent cases ({n_days} days), the plan's minimum."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed (zero spread), so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main measure's t is 2 or more and the top third's mean return minus drift is below 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "The main measure's t is -2 or less: stretched up days are followed by gains beyond drift."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "A confirming t with a failed supporting check is inconclusive."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
