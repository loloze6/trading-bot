import json
import numpy as np
import pandas as pd
from scipy import stats


def _comp_series(df, cid, field):
    """Return a float Series of debug_info.components.<cid>.<field>, NaN where missing."""
    flat = "debug_info.components.%s.%s" % (cid, field)
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").astype(float)
    if "debug_info.components" in df.columns:
        vals = []
        for v in df["debug_info.components"].values:
            out = np.nan
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(cid)
                if isinstance(c, dict):
                    x = c.get(field)
                    try:
                        out = float(x) if x is not None else np.nan
                    except Exception:
                        out = np.nan
            vals.append(out)
        return pd.Series(vals, index=df.index, dtype=float)
    if "debug_info" in df.columns:
        vals = []
        for v in df["debug_info"].values:
            out = np.nan
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                comps = d.get("components")
                if isinstance(comps, dict):
                    c = comps.get(cid)
                    if isinstance(c, dict):
                        x = c.get(field)
                        try:
                            out = float(x) if x is not None else np.nan
                        except Exception:
                            out = np.nan
            vals.append(out)
        return pd.Series(vals, index=df.index, dtype=float)
    return pd.Series(np.nan, index=df.index, dtype=float)


def _prep(df):
    d = df.copy()
    if "timestamp" in d.columns:
        d = d.sort_values("timestamp")
    d = d.reset_index(drop=True)
    return d


def measure(bars):
    threshold_words = "Welch t >= 2 confirms (with the supporting check), Welch t <= -2 rejects, otherwise inconclusive"
    main_name = "next-day excess return, held_rise upper half minus lower half (regime bars)"

    # ---------- coin mean daily return over all windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            d = _prep(df)
            c = pd.to_numeric(d["close"], errors="coerce").astype(float)
            r = (c.shift(-1) / c - 1.0).dropna()
            rets.append(r.values)
        allr = np.concatenate(rets) if len(rets) else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if allr.size else np.nan

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    # ---------- criterion data ----------
    case_excess = []
    case_held = []
    pos_excess = []

    for coin, wins in bars.items():
        for w, df in wins.items():
            d = _prep(df)
            c = pd.to_numeric(d["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").astype(float).fillna(0.0)
            regime = d["regime"].astype(str)
            r = c / c.shift(1) - 1.0

            # falling profile: 60-bar price evolution below -10 (%)
            pe = (c / c.shift(60) - 1.0) * 100.0
            falling = pe < -10.0
            # rise: yesterday's return over the 20-day std of daily returns
            r_prev = r.shift(1)
            sd_incl = r.rolling(20, min_periods=20).std(ddof=1).shift(1)
            sd_excl = r.rolling(20, min_periods=20).std(ddof=1).shift(2)
            rise_ok = ((r_prev / sd_incl) >= 2.0) | ((r_prev / sd_excl) >= 2.0)
            computable = pe.notna() & sd_incl.notna() & r_prev.notna()
            situation = np.where(computable.values,
                                 (falling & rise_ok).values,
                                 (regime == "trending").values)
            situation = pd.Series(situation, index=d.index).astype(bool)

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            # next-day excess return
            nxt = c.shift(-1) / c - 1.0
            exc = nxt - coin_mean[coin]
            held = _comp_series(d, "held_rise", "post_pipeline_value")
            reg = regime == "trending"
            m = reg & exc.notna() & held.notna()
            case_excess.extend(exc[m].tolist())
            case_held.extend(held[m].tolist())
            mp = reg & (fc > 0) & exc.notna()
            pos_excess.extend(exc[mp].tolist())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_words},
            "supporting_check": None,
            "counts": {"regime cases": int(len(case_excess)), "upper half": 0, "lower half": 0},
            "decided_by": "No bar has a non-zero forecast, so neither the situation nor the idea can be observed.",
            "reading": "none",
        }

    agreement = n_agree / n_active
    passed = agreement >= 0.9
    reading = ("The situation is recomputed from prices as 60-bar price change below -10 % and yesterday's return at least 2 "
               "times the 20-day std of daily returns (window ending yesterday or the day before), falling back to regime "
               "'trending' where a window lacks history; the median and halves are pooled over all coins and windows, upper "
               "half = held_rise post_pipeline_value at or above the median.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_words},
            "supporting_check": None,
            "counts": {"regime cases": int(len(case_excess))},
            "decided_by": "Fewer than 90 % of the active bars are long bars of a falling market the day after a rise of at least 2 usual moves.",
            "reading": reading,
        }

    exc = np.array(case_excess, dtype=float)
    held = np.array(case_held, dtype=float)
    n_cases = int(exc.size)
    if n_cases > 0:
        med = float(np.median(held))
        up = exc[held >= med]
        lo = exc[held < med]
    else:
        up = np.array([])
        lo = np.array([])
    n_up = int(up.size)
    n_lo = int(lo.size)
    counts = {"regime cases": n_cases, "upper half": n_up, "lower half": n_lo,
              "forecast > 0 regime bars": int(len(pos_excess))}

    sup_val = float(np.mean(pos_excess)) if len(pos_excess) else None
    sup_pass = (sup_val is not None) and (sup_val > 0)
    supporting = {"name": "mean excess next-day return of regime bars with forecast > 0",
                  "value": sup_val, "passed": bool(sup_pass) if sup_val is not None else None}

    if n_cases < 60 or n_up < 30 or n_lo < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name,
                             "value": float(np.mean(up) - np.mean(lo)) if (n_up > 0 and n_lo > 0) else None,
                             "statistic": None, "threshold": threshold_words},
            "supporting_check": supporting,
            "counts": counts,
            "decided_by": "Fewer than 60 regime cases, or fewer than 30 in either half: the minimum counts are not reached.",
            "reading": reading,
        }

    diff = float(np.mean(up) - np.mean(lo))
    t = stats.ttest_ind(up, lo, equal_var=False).statistic
    t = float(t) if np.isfinite(t) else 0.0

    if t >= 2.0 and sup_pass:
        status = "confirmed"
        decided = "Welch t >= 2 (upper half minus lower half) and the mean excess return of forecast > 0 regime bars is above 0."
    elif t >= 2.0:
        status = "inconclusive"
        decided = "Welch t >= 2 but the supporting check fails: a confirming t with a failed check decides nothing."
    elif t <= -2.0:
        status = "rejected"
        decided = "Welch t <= -2: a better-held rise is followed by a smaller day-two return."
    else:
        status = "inconclusive"
        decided = "Welch t between -2 and 2 decides nothing."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": diff,
                         "statistic": {"name": "Welch t", "value": t},
                         "threshold": threshold_words},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
