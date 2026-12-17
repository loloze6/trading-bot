import json
import numpy as np
import pandas as pd
from scipy import stats


def _parse_components(val):
    if isinstance(val, dict):
        return val
    if isinstance(val, str):
        try:
            d = json.loads(val)
            return d if isinstance(d, dict) else None
        except Exception:
            return None
    return None


def _raw_lag(df):
    """Raw value of component 'lag' (coin 1d log return minus market 1d log return)."""
    n = len(df)
    raw = pd.Series(np.nan, index=df.index, dtype=float)
    col = "debug_info.components.lag.last_history_value"
    if col in df.columns:
        raw = pd.to_numeric(df[col], errors="coerce").astype(float)
    elif "debug_info.components" in df.columns:
        vals = []
        for v in df["debug_info.components"].values:
            d = _parse_components(v)
            x = np.nan
            if d is not None:
                comp = d.get("lag")
                if isinstance(comp, dict):
                    try:
                        x = float(comp.get("last_history_value"))
                    except (TypeError, ValueError):
                        x = np.nan
            vals.append(x)
        raw = pd.Series(vals, index=df.index, dtype=float)
    # Where not recorded, recompute from prices (inside the window only)
    if raw.isna().any() and "market_return" in df.columns:
        close = pd.to_numeric(df["close"], errors="coerce").astype(float)
        coin_lr = np.log(close / close.shift(1))
        mkt = pd.to_numeric(df["market_return"], errors="coerce").astype(float)
        mkt_lr = np.log1p(mkt)
        recomputed = coin_lr - mkt_lr
        raw = raw.fillna(recomputed)
    return raw


def measure(bars):
    THRESH_T = 2.0
    MIN_BARS = 300
    MIN_DAYS = 100

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    # ---------- 2. Collect cases ----------
    rows = []
    for coin, windows in bars.items():
        # coin's mean daily return over all windows together
        all_rets = []
        prepared = []
        for w, df in windows.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fwd = close.shift(-1) / close - 1.0  # next bar's return, same window
            all_rets.append(fwd.dropna().values)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            raw = _raw_lag(df)

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & raw.notna() & (raw < 0) & (fc > 0)
            n_agree += int(agree.sum())

            prepared.append((df, fc, fwd))
        if not all_rets:
            continue
        cat = np.concatenate(all_rets) if all_rets else np.array([])
        coin_mean = float(np.mean(cat)) if len(cat) else np.nan
        for df, fc, fwd in prepared:
            ts = pd.to_datetime(df["timestamp"], utc=True)
            mask = fc.notna() & (fc > 0) & fwd.notna()
            for i in np.where(mask.values)[0]:
                rows.append({
                    "coin": coin,
                    "day": ts.iloc[i].normalize(),
                    "f": float(fc.iloc[i]),
                    "x": float(fwd.iloc[i]) - coin_mean,
                })

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    threshold_txt = "confirm: weighted mean > 0 with t >= 2 (and Spearman > 0); reject: weighted mean < 0 with t <= -2"
    main_name = "forecast-weighted mean next-bar excess return (vs coin's mean daily return), forecast > 0"

    if agreement is not None and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"bars with forecast > 0": None, "distinct days": None},
            "decided_by": "Fewer than 90% of active bars are long bars where the coin's 1-day log return fell short of the market's (raw gap < 0), as the Fidelity's situation and long side require.",
            "reading": "none",
        }

    cases = pd.DataFrame(rows, columns=["coin", "day", "f", "x"])
    n_bars = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_bars else 0
    counts = {"bars with forecast > 0": n_bars, "distinct days": n_days}

    reading = ("Cases are all bars with forecast > 0 that have a next bar in the same window (no regime filter beyond the forecast itself); "
               "the coin's mean is its mean 1-bar return over all its windows; the t of the forecast-weighted mean uses a day-clustered "
               "standard error sqrt(D/(D-1) * sum_days(sum_i f_i*(x_i - m))^2) / sum f; the plan's 'fewer is inconclusive' for "
               "minimum counts is reported as 'not observable' per the workflow.")

    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": passed}

    if n_bars < MIN_BARS or n_days < MIN_DAYS:
        which = []
        if n_bars < MIN_BARS:
            which.append(f"{n_bars} bars with forecast > 0 (< 300)")
        if n_days < MIN_DAYS:
            which.append(f"{n_days} distinct days (< 100)")
        # still report what can be computed
        val = None
        if n_bars > 0 and cases["f"].sum() > 0:
            val = float((cases["f"] * cases["x"]).sum() / cases["f"].sum())
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": val, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Minimum count not reached: " + "; ".join(which) + ".",
            "reading": reading,
        }

    f = cases["f"].values
    x = cases["x"].values
    W = f.sum()
    m = float((f * x).sum() / W)
    cases["dev"] = f * (x - m)
    per_day = cases.groupby("day")["dev"].sum().values
    D = len(per_day)
    var = (D / (D - 1)) * float(np.sum(per_day ** 2)) / (W ** 2) if D > 1 else np.nan
    se = float(np.sqrt(var)) if np.isfinite(var) else np.nan
    t = float(m / se) if (se is not None and np.isfinite(se) and se > 0) else float("nan")

    rho, _ = stats.spearmanr(f, x)
    rho = float(rho) if np.isfinite(rho) else None
    sup_pass = bool(rho is not None and rho > 0)

    if np.isfinite(t) and m > 0 and t >= THRESH_T and sup_pass:
        status = "confirmed"
        decided = "Confirm rule met: forecast-weighted mean excess return positive with t >= 2 and Spearman correlation above 0."
    elif np.isfinite(t) and m < 0 and t <= -THRESH_T:
        status = "rejected"
        decided = "Reject rule met: forecast-weighted mean excess return negative with t <= -2."
    elif np.isfinite(t) and t >= THRESH_T and not sup_pass:
        status = "inconclusive"
        decided = "Inconclusive rule: t >= 2 but the Spearman correlation is at or below 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: t between -2 and 2."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {
            "name": main_name,
            "value": m,
            "statistic": {"name": "t of weighted mean, same-day cases summed", "value": (t if np.isfinite(t) else None)},
            "threshold": threshold_txt,
        },
        "supporting_check": {"name": "Spearman(forecast, next-bar excess return) > 0", "value": rho, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
