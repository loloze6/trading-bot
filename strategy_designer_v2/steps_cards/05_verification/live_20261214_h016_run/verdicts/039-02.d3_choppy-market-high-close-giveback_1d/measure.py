import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "close_loc"

    def to_time(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            mx = np.nanmax(np.abs(v.values)) if len(v) else 0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def parse_obj(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str):
            try:
                o = json.loads(x)
                return o if isinstance(o, dict) else None
            except Exception:
                return None
        return None

    def raw_values(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            raw = pd.to_numeric(df[col], errors="coerce")
        elif "debug_info.components" in df.columns:
            vals = []
            for x in df["debug_info.components"].values:
                o = parse_obj(x)
                v = np.nan
                if o is not None:
                    c = o.get(COMP)
                    c = parse_obj(c) if not isinstance(c, dict) else c
                    if isinstance(c, dict) and c.get("last_history_value") is not None:
                        try:
                            v = float(c.get("last_history_value"))
                        except Exception:
                            v = np.nan
                vals.append(v)
            raw = pd.Series(vals, index=df.index, dtype=float)
        else:
            raw = pd.Series(np.nan, index=df.index, dtype=float)
        # recompute from prices where not recorded: 2*(close-low)/(high-low) - 1
        h = pd.to_numeric(df["high"], errors="coerce")
        l = pd.to_numeric(df["low"], errors="coerce")
        c = pd.to_numeric(df["close"], errors="coerce")
        rng = (h - l).replace(0, np.nan)
        recomputed = 2.0 * (c - l) / rng - 1.0
        return raw.where(raw.notna(), recomputed)

    # ---------- gather ----------
    rows = []
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        # coin's mean daily return over all its windows
        all_r = []
        frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.copy()
            c = pd.to_numeric(df["close"], errors="coerce").values
            nxt = np.full(len(c), np.nan)
            if len(c) > 1:
                nxt[:-1] = c[1:] / c[:-1] - 1.0
            df["_ret1"] = nxt
            all_r.append(nxt[~np.isnan(nxt)])
            frames.append(df)
        mu = float(np.mean(np.concatenate(all_r))) if all_r and sum(len(a) for a in all_r) else np.nan
        for df in frames:
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = raw_values(df)
            act = f != 0
            n_active += int(act.sum())
            # expected side: short (forecast<0) when close in upper half (raw>0), long when lower half (raw<0)
            agree = act & raw.notna() & (raw != 0) & (np.sign(f) == -np.sign(raw))
            n_agree += int(agree.sum())
            ts = to_time(df["timestamp"])
            reg = (df["regime_trend"].astype(str) == "choppy") & (df["regime_agitation"].astype(str) == "agitated")
            sel = reg & act
            sub = pd.DataFrame({
                "f": f[sel].values,
                "y": (df["_ret1"][sel] - mu).values,
                "day": ts[sel].dt.floor("D").values,
            })
            rows.append(sub)

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "pooled OLS slope of next-day excess return on forecast (regime bars, non-zero forecast)"
    thr = "confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2"
    sup_name = "mean next-day excess return on bars with forecast <= -5"
    reading = ("Situation side taken as short when the raw close location (last_history_value, recomputed from "
               "high/low/close where missing) is above mid-range and long below; regime bars are regime_trend == "
               "'choppy' and regime_agitation == 'agitated'; the slope is OLS with an intercept and day-clustered "
               "(CR1) standard errors; the coin's mean daily return pools every bar of all its windows; the plan's "
               "minimum of 100 distinct regime days is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of non-zero forecasts are short on closes above mid-range or long on "
                           "closes below mid-range, as the plan's graded close location requires (agreement %.3f)."
                           % agreement),
            "reading": reading,
        }

    data = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame(columns=["f", "y", "day"])
    n_days_all = int(data["day"].nunique()) if len(data) else 0
    data = data.dropna(subset=["f", "y", "day"])
    n_cases = int(len(data))
    n_days = int(data["day"].nunique()) if n_cases else 0

    slope = None
    tval = None
    if n_cases >= 3 and n_days >= 2 and np.var(data["f"].values) > 0:
        X = np.column_stack([np.ones(n_cases), data["f"].values.astype(float)])
        y = data["y"].values.astype(float)
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        meat = np.zeros((2, 2))
        codes = pd.factorize(data["day"])[0]
        G = codes.max() + 1
        for g in range(G):
            m = codes == g
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        k = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k)) if G > 1 and n_cases > k else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tval = float(slope / se) if se and np.isfinite(se) and se > 0 else None

    hi = data[data["f"] <= -5]
    n_hi = int(len(hi))
    sup_val = float(hi["y"].mean()) if n_hi > 0 else None
    sup_pass = (sup_val < 0) if sup_val is not None else None

    counts = {
        "distinct regime days with a non-zero forecast": n_days_all,
        "regime bars with a non-zero forecast (with next-day return)": n_cases,
        "bars with forecast <= -5": n_hi,
    }

    if n_days_all < 100:
        status = "not observable"
        decided = "Fewer than 100 distinct regime days with a non-zero forecast across all coins (%d)." % n_days_all
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed on the regime bars."
    elif slope > 0 and tval >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and high-close bars (forecast <= -5) have a negative mean next-day excess return."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: later returns rise with higher closes."
    elif slope > 0 and tval >= 2:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "t with day-clustered standard errors", "value": tval} if tval is not None else None),
            "threshold": thr,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
