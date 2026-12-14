import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "heavy_volume"
    HORIZON = 1
    MIN_DAYS = 30

    def _parse(obj):
        if obj is None:
            return None
        if isinstance(obj, float) and np.isnan(obj):
            return None
        if isinstance(obj, dict):
            return obj
        if isinstance(obj, str):
            s = obj.strip()
            if not s:
                return None
            try:
                return json.loads(s)
            except Exception:
                try:
                    return ast.literal_eval(s)
                except Exception:
                    return None
        return None

    def _comp_value(df, cid, key):
        flat = "debug_info.components.%s.%s" % (cid, key)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" in df.columns:
            for idx, raw in df["debug_info.components"].items():
                d = _parse(raw)
                if not isinstance(d, dict):
                    continue
                c = d.get(cid)
                if isinstance(c, dict) and key in c:
                    try:
                        out.at[idx] = float(c[key])
                    except Exception:
                        pass
        return out

    # ---------- pass 1: coin mean daily return over all windows ----------
    coin_rets = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            r = c[HORIZON:] / c[:-HORIZON] - 1.0
            allr.append(r[np.isfinite(r)])
        coin_rets[coin] = float(np.mean(np.concatenate(allr))) if allr and sum(len(a) for a in allr) else np.nan

    # ---------- pass 2: situation check and cases ----------
    n_active = 0
    n_agree = 0
    n_active_checkable = 0
    cases = []  # (day, excess_short, volume_ratio)

    for coin, wins in bars.items():
        mu = coin_rets.get(coin, np.nan)
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            vol = pd.to_numeric(df["volume"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

            # situation: 1-day return >= 2 x std of 20 daily returns (within the window)
            r1 = close / close.shift(1) - 1.0
            sd_incl = r1.rolling(20, min_periods=20).std(ddof=1)
            sd_excl = r1.shift(1).rolling(20, min_periods=20).std(ddof=1)
            z_incl = r1 / sd_incl
            z_excl = r1 / sd_excl
            checkable = z_incl.notna() | z_excl.notna()
            situ = (z_incl >= 2.0) | (z_excl >= 2.0)

            active = fc != 0
            act_chk = active & checkable
            n_active += int(active.sum())
            n_active_checkable += int(act_chk.sum())
            n_agree += int((act_chk & situ & (fc < 0)).sum())

            # volume ratio: recorded raw value, else recomputed from prices
            vr_rec = _comp_value(df, COMP, "last_history_value")
            vr_px = vol / vol.shift(1).rolling(20, min_periods=20).mean()
            vr = vr_rec.where(vr_rec.notna(), vr_px)

            fwd = close.shift(-HORIZON) / close - 1.0
            sel = (fc < 0) & fwd.notna() & np.isfinite(mu)
            for i in np.where(sel.values)[0]:
                ex = -(float(fwd.iloc[i]) - mu)
                day = ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else None
                cases.append((str(day), ex, float(vr.iloc[i]) if pd.notna(vr.iloc[i]) else np.nan))

    agreement = (n_agree / n_active_checkable) if n_active_checkable > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean next-day short-signed excess fade (return minus coin mean, fall positive) on forecast<0 bars"
    thr = "confirm: mean > 0 with day-clustered t >= 2 (and heavy-minus-light > 0); reject: mean < 0 with t <= -2"
    sup_name = "heavy-half minus light-half excess fade, split at median volume ratio"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars checkable": n_active_checkable},
            "decided_by": ("Fewer than 90% of the active bars are short bars on a day whose 1-day return is at least "
                           "2 standard deviations of 20 daily returns, as the plan's situation requires"
                           if agreement is not None else
                           "No active bar could be checked against the plan's sharp-rally situation"),
            "reading": "The situation is a 1-day return >= 2 x std (ddof 1) of the 20 daily returns, ending at the bar "
                       "or the bar before, recomputed from closes within each window, on active bars where it is computable.",
        }

    cdf = pd.DataFrame(cases, columns=["day", "x", "vr"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    mean_x = float(cdf["x"].mean()) if n_cases else None
    t_val = None
    if n_cases > 1 and n_days > 1:
        dev = cdf["x"] - mean_x
        s_d = dev.groupby(cdf["day"]).sum()
        var = float((s_d ** 2).sum()) / (n_cases ** 2) * (n_days / (n_days - 1))
        if var > 0:
            t_val = float(mean_x / np.sqrt(var))

    diff = None
    sup_pass = None
    vc = cdf.dropna(subset=["vr"]) if n_cases else cdf
    n_heavy = n_light = 0
    if len(vc) >= 2:
        med = float(vc["vr"].median())
        heavy = vc[vc["vr"] > med]["x"]
        light = vc[vc["vr"] <= med]["x"]
        n_heavy, n_light = int(len(heavy)), int(len(light))
        if n_heavy > 0 and n_light > 0:
            diff = float(heavy.mean() - light.mean())
            sup_pass = bool(diff > 0)

    counts = {"cases on distinct days": n_days, "cases": n_cases,
              "heavy-half cases": n_heavy, "light-half cases": n_light}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 cases on distinct days (%d), the plan's minimum count." % n_days
    elif mean_x is not None and t_val is not None and mean_x > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean short-signed excess fade is above 0 with t >= 2 and the heavy-minus-light difference is above 0."
        else:
            status = "inconclusive"
            decided = "A confirming main measure whose heavy-minus-light difference is not above 0 is inconclusive."
    elif mean_x is not None and t_val is not None and mean_x < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean short-signed excess fade is below 0 with t <= -2: sharp rallies are followed by further rises."
    else:
        status = "inconclusive"
        decided = "The t is between -2 and 2 (or not computable), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_x,
                         "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_val}
                                       if t_val is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are all bars with forecast < 0 (the record's forecast already carries the code's regime), "
                    "the coin mean is over all its windows' 1-day returns, the median split puts ratios above the median "
                    "in the heavy half and the rest in the light half using the recorded volume ratio (recomputed from "
                    "volumes if missing), and the situation is a 1-day return >= 2 std of 20 daily returns ending at the "
                    "bar or the bar before."),
    }
