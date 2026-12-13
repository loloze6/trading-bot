import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.scaled_rise.last_history_value"
    TH = 2.0
    MIN_CASES = 100
    MIN_DAYS = 60

    # ---------- 1. Situation check: active bars must be up days, forecast short ----------
    n_active = 0
    n_agree = 0
    case_rows = []  # (coin, day, forecast, excess next-day return)

    for coin, wins in bars.items():
        # The coin's mean daily return over all its windows together (never across windows)
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            r = c[1:] / c[:-1] - 1.0
            all_rets.append(r[np.isfinite(r)])
        if all_rets:
            allr = np.concatenate(all_rets)
            coin_mean = float(np.mean(allr)) if len(allr) else np.nan
        else:
            coin_mean = np.nan

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
            else:
                raw = np.full(len(df), np.nan)
            prev = np.concatenate([[np.nan], close[:-1]])
            price_up = close > prev  # False where prev is NaN
            # Up day: the raw component max(0, r)/s30 > 0 where recorded, else the close rose
            up = np.where(np.isfinite(raw), raw > 0, price_up)

            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & up & (fc < 0)).sum())

            # cases: forecast < 0 inside the plan's regime, with a next bar in the same window
            trend = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else np.array([""] * len(df))
            agit = df["regime_agitation"].astype(str).to_numpy() if "regime_agitation" in df.columns else np.array([""] * len(df))
            in_reg = (trend == "falling") & (agit == "agitated")
            nxt = np.concatenate([close[1:], [np.nan]])
            r_next = nxt / close - 1.0
            days = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").to_numpy()
            for i in range(len(df)):
                if (np.isfinite(fc[i]) and fc[i] < 0 and in_reg[i]
                        and np.isfinite(r_next[i]) and np.isfinite(coin_mean)):
                    case_rows.append((coin, days[i], fc[i], r_next[i] - coin_mean))

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    reading = ("Cases are the bars with forecast < 0 that lie in the header's falling agitated regime "
               "(regime_trend == 'falling' and regime_agitation == 'agitated') and have a next close in the "
               "same window, the coin's mean daily return is pooled over all its windows, and the t is the mean "
               "over the day-clustered standard error sqrt(sum over days of (summed deviations)^2) / N.")

    main_name = "mean short gain before costs against holding: (-forecast/10) x next-day excess return x (-1)"
    thr = "confirm: > 0 with t >= 2 and Spearman > 0; reject: < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} active bars are up days with a short forecast, "
                           "below the 90 % the plan's situation (shorts on up days only) requires."),
            "reading": reading,
        }

    # ---------- 2. The criterion ----------
    n_cases = len(case_rows)
    if n_cases > 0:
        cdf = pd.DataFrame(case_rows, columns=["coin", "day", "f", "ex"])
        cdf["gain"] = (-cdf["f"] / 10.0) * cdf["ex"] * (-1.0)
        n_days = int(cdf["day"].nunique())
    else:
        cdf = None
        n_days = 0

    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    value = None
    tval = None
    rho = None
    if n_cases >= 2:
        g = cdf["gain"].to_numpy(dtype=float)
        value = float(np.mean(g))
        dev = cdf.assign(d=g - value).groupby("day")["d"].sum().to_numpy()
        se = float(np.sqrt(np.sum(dev ** 2))) / n_cases
        tval = float(value / se) if se > 0 else None
        if cdf["f"].abs().nunique() > 1 and cdf["ex"].nunique() > 1:
            rho_res = stats.spearmanr(cdf["f"].abs().to_numpy(), (-cdf["ex"]).to_numpy())
            rho = float(rho_res[0]) if np.isfinite(rho_res[0]) else None

    sup_pass = None if rho is None else bool(rho > 0)

    main = {"name": main_name, "value": value,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": tval}
                          if tval is not None else None),
            "threshold": thr}
    sup = {"name": "Spearman(|forecast|, next-day excess decline)", "value": rho, "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} cases (need 100) on {n_days} distinct days (need 60).")
    elif value is None or tval is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and tval >= TH:
        if sup_pass:
            status = "confirmed"
            decided = "The main measure is above 0 with t >= 2 and the supporting Spearman correlation is above 0."
        else:
            status = "inconclusive"
            decided = "A confirming t with a supporting correlation at or below 0 is inconclusive."
    elif value < 0 and tval <= -TH:
        status = "rejected"
        decided = "The main measure is below 0 with t <= -2: up days in the regime are followed by excess rises."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
