import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    T_CONF = 2.0
    MIN_CASES = 100
    MIN_DAYS = 50

    # ------------------------------------------------------------------ helpers
    def _parse_cell(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def comp_raw(df, cid, field="last_history_value"):
        col = f"debug_info.components.{cid}.{field}"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse_cell(v)
                if isinstance(d, dict):
                    c = d.get(cid)
                    if isinstance(c, str):
                        c = _parse_cell(c)
                    if isinstance(c, dict) and field in c:
                        try:
                            out[i] = float(c[field])
                        except Exception:
                            pass
        return out

    def recompute(close, i, period=60, recent=3):
        # fallback when a raw value is not recorded: rebuild from closes in the window
        lo = max(0, i - period + 1)
        seg = close[lo:i + 1]
        if len(seg) < 2 or not np.all(np.isfinite(seg)):
            return np.nan, np.nan
        j = int(np.argmax(seg))
        hi = seg[j]
        fall = hi - close[i]
        if i - recent >= 0 and fall > 0:
            rec = close[i - recent] - close[i]
            share = min(max(rec, 0.0), fall) / fall
        else:
            share = 0.0
        bars_since_high = len(seg) - 1 - j
        age = float(min(max(bars_since_high - recent, 0), period - 1 - recent))
        return share, age

    # ------------------------------------------------- 1. situation check
    n_active = 0
    n_agree = 0
    # coin mean 5-bar return over all windows (non-overlapping grid)
    coin_mean = {}
    cases = []  # (coin, day, forecast, ret)

    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            share = comp_raw(df, "burst_share")
            age = comp_raw(df, "leg_age")

            for i in range(len(df)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                s, a = share[i], age[i]
                if not (np.isfinite(s) and np.isfinite(a)):
                    rs, ra = recompute(close, i)
                    s = s if np.isfinite(s) else rs
                    a = a if np.isfinite(a) else ra
                situation = np.isfinite(s) and np.isfinite(a) and s > 0 and a > 0
                if situation and f > 0:
                    n_agree += 1

            # grid returns
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            rt = df["regime_trend"].astype(str).str.lower().to_numpy()
            ra_ = df["regime_agitation"].astype(str).str.lower().to_numpy()
            for i in range(0, len(df) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if rt[i] == "falling" and ra_[i] == "agitated":
                    f = fc[i]
                    if not np.isfinite(f) or pd.isna(ts.iloc[i]):
                        continue
                    cases.append((coin, ts.iloc[i].strftime("%Y-%m-%d"), float(f), r))
        coin_mean[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("The situation is a bar whose raw burst share is above 0 and whose raw leg age is above 0 "
               "(a fall from the 60-day closing high, partly in the last 3 days, after the leg ran beyond 3 days), "
               "on the long side; cases are falling-agitated grid bars including forecast 0, the slope is OLS of "
               "excess return on forecast with a day-clustered standard error (G/(G-1) correction), the top third "
               "is the nonzero-forecast cases at or above the 2/3 quantile of nonzero forecasts, and distinct days "
               "are counted on the nonzero-forecast cases.")

    main_name = "pooled slope of excess 5-bar return on forecast"
    thr = "confirm: slope > 0 with t >= 2 (and top-third mean excess > 0); reject: slope < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the bars with a nonzero forecast are long bars of a 60-day leg "
                           "down with part of the fall in the last 3 days and an age beyond 3 days (below 90 %)."),
            "reading": reading,
        }

    # ------------------------------------------------- 2. criterion
    cdf = pd.DataFrame(cases, columns=["coin", "day", "f", "r"])
    if len(cdf):
        cdf["m"] = cdf["coin"].map(coin_mean)
        cdf["x"] = cdf["r"] - cdf["m"]
        cdf = cdf.dropna(subset=["f", "x"])
    nz = cdf[cdf["f"] != 0] if len(cdf) else cdf
    n_nz = int(len(nz))
    n_days = int(nz["day"].nunique()) if n_nz else 0
    counts = {"grid cases with a nonzero forecast": n_nz,
              "distinct days": n_days,
              "regime grid cases": int(len(cdf))}

    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": passed}

    if n_nz < MIN_CASES or n_days < MIN_DAYS:
        miss = []
        if n_nz < MIN_CASES:
            miss.append(f"{n_nz} grid cases with a nonzero forecast (< {MIN_CASES})")
        if n_days < MIN_DAYS:
            miss.append(f"{n_days} distinct days (< {MIN_DAYS})")
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The plan's minimum counts are not reached: " + "; ".join(miss) + ".",
            "reading": reading,
        }

    x = cdf["f"].to_numpy(float)
    y = cdf["x"].to_numpy(float)
    xm, ym = x.mean(), y.mean()
    dx = x - xm
    sxx = float(np.sum(dx ** 2))
    slope, tval = None, None
    if sxx > 0:
        slope = float(np.sum(dx * (y - ym)) / sxx)
        e = (y - ym) - slope * dx
        g = pd.Series(dx * e).groupby(cdf["day"].to_numpy()).sum().to_numpy()
        G = len(g)
        var = float(np.sum(g ** 2)) / sxx ** 2
        if G > 1:
            var *= G / (G - 1)
        se = np.sqrt(var)
        tval = float(slope / se) if se > 0 else None

    q = float(np.quantile(nz["f"].to_numpy(float), 2.0 / 3.0))
    top = nz[nz["f"] >= q]
    top_mean = float(top["x"].mean()) if len(top) else None
    top_pass = (top_mean is not None) and bool(top_mean > 0)
    counts["top-third cases"] = int(len(top))

    if slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t cannot be computed (no spread in forecasts or zero error), so the result is inconclusive."
    elif slope > 0 and tval >= T_CONF and top_pass:
        status = "confirmed"
        decided = f"The slope is positive with t = {tval:.2f} >= 2 and the top-third mean excess return is above 0."
    elif slope > 0 and tval >= T_CONF and not top_pass:
        status = "inconclusive"
        decided = f"The slope is positive with t = {tval:.2f} >= 2 but the top-third mean excess return is not above 0."
    elif slope < 0 and tval <= -T_CONF:
        status = "rejected"
        decided = f"The slope is negative with t = {tval:.2f} <= -2."
    else:
        status = "inconclusive"
        decided = f"The slope's t = {tval:.2f} lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": ({"name": "t (cases of the same day summed)", "value": tval}
                                       if tval is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": "top-third nonzero-forecast mean excess 5-bar return",
                             "value": top_mean, "passed": top_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
