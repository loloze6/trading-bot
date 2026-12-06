import json
import numpy as np
import pandas as pd
from scipy import stats

COMP_ID = "fall_low_close"


def _parse_components(val):
    if isinstance(val, dict):
        return val
    if isinstance(val, str):
        try:
            d = json.loads(val)
            return d if isinstance(d, dict) else None
        except Exception:
            try:
                import ast
                d = ast.literal_eval(val)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
    return None


def _raw_component(df):
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    out = pd.Series(np.nan, index=df.index, dtype=float)
    if "debug_info.components" in df.columns:
        for idx, v in df["debug_info.components"].items():
            d = _parse_components(v)
            if not d:
                continue
            c = d.get(COMP_ID)
            if isinstance(c, dict) and "last_history_value" in c:
                try:
                    out.at[idx] = float(c["last_history_value"])
                except Exception:
                    pass
    return out


def measure(bars):
    # ---------- per-coin mean daily return over all windows together ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            if len(c) > 1:
                r = c[1:] / c[:-1] - 1.0
                rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    n_active = 0
    n_agree = 0
    xs, ys = [], []

    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            high = pd.to_numeric(df["high"], errors="coerce")
            low = pd.to_numeric(df["low"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_component(df)
            prev = close.shift(1)
            nxt = close.shift(-1)

            # situation: down day with the close below the high (raw component > 0)
            down = close < prev
            rng = (high - low)
            loc = (high - close) / rng.where(rng > 0)
            recomputed_pos = down & (loc > 0)
            situation = np.where(
                raw.notna(),
                (raw > 0) & (down | prev.isna()),
                recomputed_pos,
            )
            situation = pd.Series(situation, index=df.index).astype(bool)

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            # main measure cases: regime bars with forecast > 0, next-day return in window
            reg = (df["regime_trend"].astype(str) == "falling") & \
                  (df["regime_agitation"].astype(str) == "agitated")
            r1 = nxt / close - 1.0
            m = reg & (fc > 0) & r1.notna() & np.isfinite(r1) & np.isfinite(coin_mean[coin])
            if m.any():
                xs.extend(fc[m].astype(float).tolist())
                ys.extend((r1[m] - coin_mean[coin]).astype(float).tolist())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    reading = ("Down-day regime bars are the pooled cases used in the regression: bars with regime_trend 'falling' "
               "and regime_agitation 'agitated', forecast above 0 and a next close inside the same window; "
               "the slope t is the ordinary OLS t (slope / its standard error) and the situation check takes the "
               "recorded raw component (>0, down day) where present, recomputing down day and close-below-high from prices elsewhere.")

    threshold = "slope t >= 2 with forecast-weighted mean excess > 0 to confirm; t <= -2 to reject; at least 100 down-day regime bars"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long on down days closing below "
                           "their high (the plan's situation), so the config does not do what the Fidelity says."),
            "reading": reading,
        }

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n = len(x)

    slope = None
    t_slope = None
    if n >= 3 and np.ptp(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
    wmean = float(np.sum(x * y) / np.sum(x)) if n > 0 and np.sum(x) > 0 else None
    sup_pass = (wmean > 0) if wmean is not None else None

    if n < 100:
        status = "not observable"
        decided = "Fewer than 100 down-day regime bars (%d), the plan's minimum count, so the data could not show the idea." % n
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0, on at least 100 down-day regime bars."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less, on at least 100 down-day regime bars."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "A positive slope (t >= 2) with a forecast-weighted mean excess return of 0 or below."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": "slope of next-day excess return on forecast (pooled, forecast > 0 regime bars)",
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "forecast-weighted mean next-day excess return",
            "value": wmean,
            "passed": sup_pass,
        },
        "counts": {"down-day regime bars": int(n)},
        "decided_by": decided,
        "reading": reading,
    }
