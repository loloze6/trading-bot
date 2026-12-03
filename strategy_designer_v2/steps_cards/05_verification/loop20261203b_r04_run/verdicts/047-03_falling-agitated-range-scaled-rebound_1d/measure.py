import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "scaled_fall"
    H = 3

    def _parse(cell):
        if isinstance(cell, dict):
            return cell
        if isinstance(cell, str) and cell.strip():
            try:
                return json.loads(cell)
            except Exception:
                try:
                    return ast.literal_eval(cell)
                except Exception:
                    return None
        return None

    def comp_series(df, key):
        flat = f"debug_info.components.{COMP}.{key}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = []
        if "debug_info.components" in df.columns:
            for cell in df["debug_info.components"].tolist():
                d = _parse(cell)
                v = np.nan
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict) and key in c:
                        try:
                            v = float(c[key]) if c[key] is not None else np.nan
                        except Exception:
                            v = np.nan
                out.append(v)
        else:
            out = [np.nan] * len(df)
        return pd.Series(out, dtype=float)

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    cases = []
    coin_grid_returns = {}

    for coin, wins in bars.items():
        coin_grid_returns.setdefault(coin, [])
        for w, df0 in wins.items():
            if df0 is None or len(df0) == 0:
                continue
            df = df0.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            raw = comp_series(df, "last_history_value").values
            post = comp_series(df, "post_pipeline_value").values
            n = len(df)

            prev = np.r_[np.nan, close[:-1]]
            down_price = close < prev  # False on first row (nan comparison)
            situation = np.where(~np.isnan(raw), raw > 0, down_price)

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            # grid
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            rt = df["regime_trend"].astype(str).str.lower().values
            ra = df["regime_agitation"].astype(str).str.lower().values
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                coin_grid_returns[coin].append(r)
                if rt[i] == "falling" and ra[i] == "agitated" and fc[i] > 0:
                    day = ts.iloc[i].strftime("%Y-%m-%d") if pd.notna(ts.iloc[i]) else f"{w}-{i}"
                    cases.append({"coin": coin, "day": day, "ret": r,
                                  "post": post[i] if np.isfinite(post[i]) else np.nan})

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean excess 3-bar return of in-regime long cases (vs coin's mean 3-bar return)"
    main_thr = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2"
    sup_name = "OLS slope of excess 3-bar return on post_pipeline_value"
    reading = ("Situation = component raw value > 0 (a down close; from prices where the raw value is not recorded) "
               "with forecast > 0; cases are grid bars (0,3,6,... per window) with a full 3-bar forward return in the window, "
               "regime_trend 'falling' and regime_agitation 'agitated', forecast > 0; the coin's mean is the mean of its "
               "non-overlapping grid 3-bar returns over all its windows; main t is day-clustered (deviations summed per UTC day, "
               "G/(G-1) correction); the slope t is the ordinary OLS t on cases with a recorded post_pipeline_value; "
               "case days are distinct UTC dates.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement) if agreement is not None else None, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are down days with a positive (long) forecast, "
                           "so the config does not do what the Fidelity's situation and side state."
                           if n_active > 0 else "No bar has a non-zero forecast, so the situation cannot be matched."),
            "reading": reading,
        }

    coin_mean = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_grid_returns.items()}
    cdf = pd.DataFrame(cases, columns=["coin", "day", "ret", "post"])
    if len(cdf):
        cdf["excess"] = cdf["ret"] - cdf["coin"].map(coin_mean)
        cdf = cdf[np.isfinite(cdf["excess"])]
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    counts = {"distinct case days": n_days, "cases": n_cases}

    # main measure
    mean_ex = None
    t_main = None
    if n_cases >= 2:
        mean_ex = float(cdf["excess"].mean())
        dev = cdf["excess"] - mean_ex
        S = dev.groupby(cdf["day"]).sum().values
        G = len(S)
        if G >= 2:
            var = (G / (G - 1)) * float(np.sum(S ** 2)) / (n_cases ** 2)
            se = np.sqrt(var)
            t_main = float(mean_ex / se) if se > 0 else None
    elif n_cases == 1:
        mean_ex = float(cdf["excess"].iloc[0])

    # supporting slope
    slope = None
    t_slope = None
    if n_cases:
        s = cdf[np.isfinite(cdf["post"])]
        if len(s) >= 3 and np.ptp(s["post"].values) > 0:
            lr = stats.linregress(s["post"].values, s["excess"].values)
            slope = float(lr.slope)
            if lr.stderr and lr.stderr > 0:
                t_slope = float(lr.slope / lr.stderr)
    sup_passed = (slope is not None and t_slope is not None and slope > 0 and t_slope >= 1)

    main_block = {"name": main_name, "value": mean_ex,
                  "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_main}
                                if t_main is not None else None),
                  "threshold": main_thr}
    sup_block = {"name": sup_name, "value": slope,
                 "passed": (sup_passed if slope is not None else None)}
    if t_slope is not None:
        sup_block["t"] = t_slope

    if n_days < 30:
        status = "not observable"
        decided = f"Fewer than 30 distinct case days over all coins and windows ({n_days})."
    else:
        main_reject = mean_ex is not None and t_main is not None and mean_ex < 0 and t_main <= -2
        slope_reject = slope is not None and t_slope is not None and slope < 0 and t_slope <= -2
        main_conf = mean_ex is not None and t_main is not None and mean_ex > 0 and t_main >= 2
        if main_reject or slope_reject:
            status = "rejected"
            decided = ("Reject: the mean excess return is negative with t <= -2."
                       if main_reject else
                       "Reject: the slope of excess return on the forecast is negative with t <= -2.")
        elif main_conf and sup_passed:
            status = "confirmed"
            decided = "Confirm: mean excess return positive with t >= 2 and slope positive with t >= 1."
        else:
            status = "inconclusive"
            if main_conf:
                decided = "Inconclusive: main t >= 2 but the slope t is below 1 and above -2."
            else:
                decided = "Inconclusive: the main t is between -2 and 2 and no reject rule holds."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main_block,
        "supporting_check": sup_block,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
