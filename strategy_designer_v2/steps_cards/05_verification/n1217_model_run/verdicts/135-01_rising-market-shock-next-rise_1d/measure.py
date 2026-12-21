import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def _parse_components(val):
    if isinstance(val, dict):
        return val
    if isinstance(val, str) and val.strip():
        try:
            return json.loads(val)
        except Exception:
            try:
                return ast.literal_eval(val)
            except Exception:
                return {}
    return {}


def _component_raw(df, cid):
    """Raw value (last_history_value) of component cid, NaN where not recorded."""
    flat = f"debug_info.components.{cid}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    if "debug_info.components" in df.columns:
        out = []
        for v in df["debug_info.components"].values:
            d = _parse_components(v)
            x = np.nan
            if isinstance(d, dict):
                c = d.get(cid)
                if isinstance(c, dict):
                    try:
                        x = float(c.get("last_history_value"))
                    except Exception:
                        x = np.nan
            out.append(x)
        return pd.Series(out, index=df.index, dtype=float)
    return pd.Series(np.nan, index=df.index, dtype=float)


def measure(bars):
    rows = []
    coin_means = {}

    for coin, wins in bars.items():
        # coin's mean daily return over all windows together (holding the coin)
        all_r = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
            fwd = c.shift(-1) / c - 1.0
            all_r.append(fwd.dropna().values)
        allr = np.concatenate(all_r) if len(all_r) else np.array([])
        coin_means[coin] = float(np.mean(allr)) if allr.size else np.nan

        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            r_today = c / c.shift(1) - 1.0  # inside the window only
            fwd = c.shift(-1) / c - 1.0
            # price fallback for |r|/s with a 20-day std
            s20 = r_today.rolling(20, min_periods=20).std()
            up_raw = _component_raw(df, "shock_up")
            dn_raw = _component_raw(df, "shock_down")
            rec = up_raw.notna() | dn_raw.notna()
            shock_rec = up_raw.fillna(0).abs() + dn_raw.fillna(0).abs()
            shock_px = (r_today.abs() / s20).where(s20 > 0)
            shock = shock_rec.where(rec, shock_px)
            # sign of the day's move: from components where recorded, else from price
            sign_rec = pd.Series(np.where(up_raw.fillna(0) != 0, 1,
                                          np.where(dn_raw.fillna(0) != 0, -1, 0)),
                                 index=df.index, dtype=float)
            sign_px = np.sign(r_today)
            day_sign = sign_rec.where(rec & (sign_rec != 0), sign_px)
            trend = df["regime_trend"].astype(str) if "regime_trend" in df.columns else pd.Series("unknown", index=df.index)
            rows.append(pd.DataFrame({
                "coin": coin, "window": w,
                "forecast": fc.values,
                "shock": shock.values,
                "day_sign": day_sign.values,
                "fwd": fwd.values,
                "rising": (trend == "rising").values,
            }))

    if not rows:
        return {"status": "not observable",
                "situation_check": {"agreement": None, "passed": False},
                "main_measure": None, "supporting_check": None, "counts": {},
                "decided_by": "no bars in the record", "reading": "none"}

    d = pd.concat(rows, ignore_index=True)

    # ---- 1. situation check: active bars must be shock bars (|r|/s > 0), long ----
    active = d["forecast"].notna() & (d["forecast"] != 0)
    n_active = int(active.sum())
    if n_active > 0:
        a = d[active]
        ok = (a["shock"].fillna(0) > 0) & (a["forecast"] > 0)
        agreement = float(ok.mean())
    else:
        agreement = 0.0
    passed = agreement >= 0.90

    reading = ("Rising-regime bars are those with regime_trend == 'rising' and a non-missing forecast "
               "(zero forecasts included) and a next-day return inside the window; the excess return subtracts "
               "the coin's mean one-day return over all its windows; the slope is ordinary least squares with an "
               "intercept, pooled over coins and windows, t = slope / its standard error; the top fifth is the "
               "pooled rising-regime bars with forecast at or above the 80th percentile; up/down-shock days are "
               "read from the non-zero shock_up/shock_down raw value (the bar's own return where not recorded).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None, "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": (f"only {agreement:.1%} of the {n_active} active bars are shock days (|r|/s > 0) "
                           "with a long forecast, below 90%: the config does not do what the Fidelity situation "
                           "(rising market, absolute shock, long) says."),
            "reading": reading,
        }

    # ---- 2. criterion ----
    d["excess"] = d["fwd"] - d["coin"].map(coin_means)
    sel = d[d["rising"] & d["forecast"].notna() & d["excess"].notna()].copy()
    n_rising = int(len(sel))

    slope = t = None
    if n_rising >= 3 and sel["forecast"].nunique() > 1:
        lr = stats.linregress(sel["forecast"].values, sel["excess"].values)
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    if n_rising > 0:
        q80 = float(np.quantile(sel["forecast"].values, 0.8))
        top = sel[sel["forecast"] >= q80]
    else:
        top = sel
    top_up = top[top["day_sign"] > 0]
    top_dn = top[top["day_sign"] < 0]
    n_up, n_dn = int(len(top_up)), int(len(top_dn))
    m_up = float(top_up["excess"].mean()) if n_up else None
    m_dn = float(top_dn["excess"].mean()) if n_dn else None
    support_pass = (m_up is not None and m_dn is not None and m_up > 0 and m_dn > 0)

    counts = {"rising-regime bars with a forecast": n_rising,
              "top-fifth up-shock bars": n_up,
              "top-fifth down-shock bars": n_dn}

    main = {"name": "OLS slope of next-day excess return on forecast, rising-regime bars",
            "value": slope,
            "statistic": {"name": "t of the slope", "value": t} if t is not None else None,
            "threshold": "confirm: slope > 0 with t >= 2 (and supporting check passes); reject: slope < 0 with t <= -2"}
    support = {"name": "top-fifth mean next-day excess return > 0 on up-shock and on down-shock days",
               "value": min(m_up, m_dn) if (m_up is not None and m_dn is not None) else None,
               "passed": bool(support_pass) if (n_up and n_dn) else None,
               "up_shock_mean": m_up, "down_shock_mean": m_dn}

    if n_rising < 300 or n_up < 30 or n_dn < 30:
        miss = []
        if n_rising < 300:
            miss.append(f"{n_rising} rising-regime bars with a forecast (< 300)")
        if n_up < 30:
            miss.append(f"{n_up} top-fifth up-shock bars (< 30)")
        if n_dn < 30:
            miss.append(f"{n_dn} top-fifth down-shock bars (< 30)")
        status = "not observable"
        decided = "Minimum count not reached: " + "; ".join(miss) + "."
    elif slope is None or t is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t >= 2 and support_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the top-fifth excess return is above 0 for both shock signs."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    elif slope > 0 and t >= 2:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the supporting check fails for at least one shock sign."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
