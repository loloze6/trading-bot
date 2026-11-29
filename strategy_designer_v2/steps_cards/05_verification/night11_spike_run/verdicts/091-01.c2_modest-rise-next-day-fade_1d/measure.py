import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    FC = "forecast"
    RAW = "debug_info.components.small_rise.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    case_rows = []      # (coin, day, next_ret, mu_coin, forecast)
    coin_rets = {}

    for coin, wins in bars.items():
        all_r = []
        per_coin_cases = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float)
            fc = df[FC].astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True)

            # daily return inside the window; sign of return / 30d std == sign of return
            ret1 = close / close.shift(1) - 1.0
            up_price = ret1 > 0
            # fallback on first bar: ScaledMoveSmallness raw in (0,1) <=> rise > 0
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                up_raw = (raw > 0) & (raw < 1)
            else:
                up_raw = pd.Series(False, index=df.index)
            up = np.where(ret1.notna(), up_price, up_raw)

            # falling profile: PriceEvolution(60) in percent, below -10 (veto is gte -10)
            evo = (close / close.shift(60) - 1.0) * 100.0
            reg = df["regime"].astype(str) if "regime" in df.columns else pd.Series("", index=df.index)
            falling = np.where(evo.notna(), evo < -10, reg == "trending")

            situ = np.asarray(up, dtype=bool) & np.asarray(falling, dtype=bool)
            active = (fc != 0) & fc.notna()
            n_active += int(active.sum())
            n_agree += int((active.values & situ & (fc.values < 0)).sum())

            # ---------- next-day returns ----------
            nxt = close.shift(-1) / close - 1.0
            all_r.extend(nxt.dropna().tolist())
            mask = (fc < 0) & nxt.notna()
            for i in np.where(mask.values)[0]:
                per_coin_cases.append((coin, ts.iloc[i].strftime("%Y-%m-%d"),
                                       float(nxt.iloc[i]), float(fc.iloc[i]),
                                       ts.iloc[i].value))
        mu = float(np.mean(all_r)) if len(all_r) else np.nan
        coin_rets[coin] = mu
        for c in per_coin_cases:
            case_rows.append(c + (mu,))

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "mean next-day return minus coin's mean daily return, short side, on forecast<0 bars"
    main_thr = "mean > 0 with day-pooled t >= 2 to confirm; mean < 0 with t <= -2 to reject"
    sup_name = "Welch t of next-day return, larger-|forecast| half minus smaller-|forecast| half"
    reading = ("Falling profile taken as the 60-bar price change in percent below -10 (regime 'trending' used where "
               "60 bars are not inside the window), the day-pooled t sums the cases' deviations per UTC day, the "
               "halves are the top and bottom floor(n/2) cases by |forecast| (middle case dropped if odd), and the "
               "minimum is unmet if either 100 cases or 60 distinct days is not reached.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("Fewer than 90% of the active bars are short bars on up days in a falling market "
                           "(daily return > 0 and 60-bar change below -10%), as the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = pd.DataFrame(case_rows, columns=["coin", "day", "r", "fc", "tsv", "mu"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_x, t_x = None, None
    if n_cases > 0:
        x = -(cases["r"] - cases["mu"])
        mean_x = float(x.mean())
        dev = (x - mean_x).groupby(cases["day"]).sum()
        D = len(dev)
        if D > 1:
            se = np.sqrt(float((dev ** 2).sum()) * D / (D - 1)) / n_cases
            t_x = float(mean_x / se) if se > 0 else None

    diff, t_w = None, None
    if n_cases >= 4:
        c = cases.assign(afc=cases["fc"].abs()).sort_values(["afc", "tsv", "coin"], kind="mergesort")
        h = n_cases // 2
        small = c["r"].iloc[:h].values
        large = c["r"].iloc[n_cases - h:].values
        if len(small) >= 2 and len(large) >= 2:
            diff = float(large.mean() - small.mean())
            tw = stats.ttest_ind(large, small, equal_var=False).statistic
            t_w = float(tw) if np.isfinite(tw) else None

    counts = {"cases": n_cases, "distinct days": n_days}
    sup_pass = None if diff is None else bool(diff < 0)
    supporting = {"name": sup_name, "value": t_w if t_w is not None else diff, "passed": sup_pass}
    main = {"name": main_name, "value": mean_x,
            "statistic": None if t_x is None else {"name": "t of the mean, cases pooled per day", "value": t_x},
            "threshold": main_thr}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = f"The plan's minimum of 100 cases on 60 distinct days is not reached ({n_cases} cases, {n_days} days)."
    elif t_x is None:
        status = "inconclusive"
        decided = "The main measure's t could not be computed, so neither confirm nor reject rule is met."
    elif mean_x > 0 and t_x >= 2 and sup_pass:
        status = "confirmed"
        decided = "Main mean above 0 with t >= 2 and the supporting difference below 0 (confirm rule)."
    elif mean_x < 0 and t_x <= -2:
        status = "rejected"
        decided = "Main mean below 0 with t <= -2: the coin rises after modest up days in falling markets (reject rule)."
    elif diff is not None and t_w is not None and diff > 0 and t_w >= 2:
        status = "rejected"
        decided = "Supporting difference above 0 with Welch t >= 2 (reject rule)."
    else:
        status = "inconclusive"
        decided = "Neither the confirm nor the reject rule is met (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
