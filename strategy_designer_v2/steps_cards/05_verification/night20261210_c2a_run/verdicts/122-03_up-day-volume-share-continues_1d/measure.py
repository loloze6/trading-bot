import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "up_vol_share"
    PERIOD = 10
    H = 5
    MIN_CASES = 100

    def _parse_components(val):
        if isinstance(val, dict):
            return val
        if isinstance(val, str):
            try:
                v = json.loads(val)
                return v if isinstance(v, dict) else {}
            except Exception:
                return {}
        return {}

    def _comp_series(df, field):
        col = "debug_info.components.%s.%s" % (COMP, field)
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").reset_index(drop=True)
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].tolist():
                d = _parse_components(v)
                c = d.get(COMP, {}) if isinstance(d, dict) else {}
                x = c.get(field, np.nan) if isinstance(c, dict) else np.nan
                try:
                    out.append(float(x))
                except Exception:
                    out.append(np.nan)
            return pd.Series(out, dtype=float)
        return pd.Series(np.nan, index=range(len(df)), dtype=float)

    def _share_from_prices(df):
        close = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
        vol = pd.to_numeric(df["volume"], errors="coerce").reset_index(drop=True)
        up = (close > close.shift(1)).astype(float)
        up[close.shift(1).isna()] = np.nan
        upvol = (up * vol).rolling(PERIOD, min_periods=PERIOD).sum()
        tot = vol.rolling(PERIOD, min_periods=PERIOD).sum()
        share = upvol / tot.replace(0, np.nan)
        return share

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin in sorted(bars.keys()):
        prepared[coin] = {}
        for w in bars[coin].keys():
            df = bars[coin][w].reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").reset_index(drop=True)
            raw = _comp_series(df, "last_history_value")
            raw_px = _share_from_prices(df)
            share = raw.where(raw.notna(), raw_px)
            post = _comp_series(df, "post_pipeline_value")
            prepared[coin][w] = (df, fc, share, post)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            situ = share.notna() & (share > 0) & (fc > 0)
            n_agree += int((active & situ).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 5-bar excess return on up_vol_share post_pipeline_value"
    thr = "confirm: slope > 0 with t >= 2 (and top-minus-bottom third > 0); reject: slope < 0 with t <= -2; at least 100 grid cases"
    sup_name = "mean excess return, top third of forecasts minus bottom third"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "independent grid cases": None},
            "decided_by": ("fewer than 90% of the bars with a non-zero forecast are long bars with a positive "
                           "up-day volume share (the plan's situation, long side)" if n_active > 0 else
                           "the record has no bar with a non-zero forecast, so the config never takes the plan's situation"),
            "reading": "situation = up-day volume share over the last 10 bars (last_history_value, recomputed from prices where missing) above 0 with a positive forecast.",
        }

    # ---------- criterion ----------
    xs, ys = [], []
    for coin, wins in prepared.items():
        all_rets = []
        cases = []
        for w, (df, fc, share, post) in wins.items():
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            n = len(close)
            for t in range(0, n - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                f = fc.iloc[t]
                if pd.notna(f) and f != 0:
                    x = post.iloc[t]
                    if pd.isna(x):
                        x = f
                    if pd.notna(x):
                        cases.append((float(x), r))
        if not all_rets:
            continue
        mu = float(np.mean(all_rets))
        for x, r in cases:
            xs.append(x)
            ys.append(r - mu)

    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    n_cases = int(len(xs))
    counts = {"independent grid cases": n_cases}
    reading = ("Grid = positions 0,5,10,... of each window with a full 5-bar forward return; coin mean = mean of all its grid "
               "5-bar returns over all windows; regressor = post_pipeline_value (forecast where missing); thirds = the "
               "floor(n/3) lowest and highest forecasts after a stable sort.")

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": "fewer than 100 independent grid cases across all coins and windows (%d)." % n_cases,
            "reading": reading,
        }

    if np.std(xs) == 0:
        slope, tval = 0.0, 0.0
    else:
        lr = stats.linregress(xs, ys)
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else 0.0

    order = np.argsort(xs, kind="mergesort")
    k = n_cases // 3
    bottom = ys[order[:k]]
    top = ys[order[-k:]]
    diff = float(np.mean(top) - np.mean(bottom)) if k > 0 else None
    sup_pass = bool(diff is not None and diff > 0)

    if slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the top-minus-bottom-third difference is above 0."
        else:
            status = "inconclusive"
            decided = "A positive slope with t >= 2 whose top-minus-bottom-third difference is not above 0 is inconclusive."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": {"name": "OLS slope t", "value": tval},
                         "threshold": thr},
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
