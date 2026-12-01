import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.run_break.last_history_value"
    H = 1

    # ---------- coin mean daily return over all windows ----------
    coin_mu = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = df["close"].astype(float).reset_index(drop=True)
            r = (c.shift(-H) / c - 1.0).dropna()
            rets.append(r)
        allr = pd.concat(rets) if rets else pd.Series(dtype=float)
        coin_mu[coin] = float(allr.mean()) if len(allr) else np.nan

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.reset_index(drop=True)
            c = d["close"].astype(float)
            f = d["forecast"].astype(float)
            raw = d[RAW].astype(float) if RAW in d.columns else pd.Series(np.nan, index=d.index)
            prev = c.shift(1)
            prev2 = c.shift(2)
            computable = prev.notna() & prev2.notna()
            price_break = (c > prev) & (prev < prev2)
            raw_break = raw.fillna(0) > 0
            sit = pd.Series(np.where(computable, price_break, raw_break), index=d.index).astype(bool)
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            n_agree += int((active & sit & (f < 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        sit_passed = agreement >= 0.9
    else:
        agreement = None
        sit_passed = True

    if not sit_passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are short forecasts on up closes that end a run of down closes, as the plan's situation requires.",
            "reading": "The situation was taken as an up close following a down close (from prices, or a positive raw component where prior closes are not in the window), on the short side; the regime is not part of this check.",
        }

    # ---------- main measure ----------
    rows = []
    for coin, wins in bars.items():
        mu = coin_mu[coin]
        for w, df in wins.items():
            d = df.reset_index(drop=True)
            c = d["close"].astype(float)
            f = d["forecast"].astype(float)
            rn = c.shift(-H) / c - 1.0
            day = pd.to_datetime(d["timestamp"], utc=True).dt.floor("D")
            m = f.notna() & (f < 0) & rn.notna() & np.isfinite(mu)
            for i in np.where(m.values)[0]:
                rows.append((day.iloc[i], -(rn.iloc[i] - mu), abs(f.iloc[i])))

    if rows:
        cases = pd.DataFrame(rows, columns=["day", "x", "w"])
        W = cases["w"].sum()
        mean_w = float((cases["x"] * cases["w"]).sum() / W) if W > 0 else np.nan
        case_days = int(cases["day"].nunique())
        n_cases = int(len(cases))
        if W > 0 and case_days >= 2:
            cases["dev"] = cases["w"] * (cases["x"] - mean_w) / W
            D = cases.groupby("day")["dev"].sum()
            G = len(D)
            se = float(np.sqrt(G / (G - 1.0) * float((D ** 2).sum())))
            t = float(mean_w / se) if se > 0 else np.nan
        else:
            t = np.nan
    else:
        mean_w, t, case_days, n_cases = np.nan, np.nan, 0, 0

    # ---------- supporting check ----------
    g_long, g_single = [], []
    for coin, wins in bars.items():
        mu = coin_mu[coin]
        for w, df in wins.items():
            d = df.reset_index(drop=True)
            c = d["close"].astype(float).values
            n = len(c)
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            for t_i in range(2, n - H):
                if not (rt[t_i] == "falling" and ra[t_i] == "calm"):
                    continue
                if not (c[t_i] > c[t_i - 1] and c[t_i - 1] < c[t_i - 2]):
                    continue
                L = 0
                j = t_i - 1
                while j >= 1 and c[j] < c[j - 1]:
                    L += 1
                    j -= 1
                if j < 1:
                    continue  # run reaches the window's start: its length is not observed
                ex = c[t_i + H] / c[t_i] - 1.0 - mu
                if not np.isfinite(ex):
                    continue
                if L >= 2:
                    g_long.append(ex)
                elif L == 1:
                    g_single.append(ex)
    if g_long and g_single:
        supp_val = float(np.mean(g_long) - np.mean(g_single))
        supp_pass = bool(supp_val < 0)
    else:
        supp_val = None
        supp_pass = None

    # ---------- decision ----------
    mv = None if not np.isfinite(mean_w) else float(mean_w)
    tv = None if not np.isfinite(t) else float(t)
    if case_days < 30:
        status = "not observable"
        decided = f"Fewer than 30 case-days ({case_days}): the plan's minimum count is not reached."
    elif mv is not None and tv is not None and mv > 0 and tv >= 2:
        if supp_pass is True:
            status = "confirmed"
            decided = "The main measure is positive with t >= 2 over at least 30 case-days, and the supporting check is below 0."
        else:
            status = "inconclusive"
            decided = "A confirming main measure whose supporting check is not below 0 (or could not be computed)."
    elif mv is not None and tv is not None and mv < 0 and tv <= -2:
        status = "rejected"
        decided = "The main measure is negative with t <= -2 over at least 30 case-days: rises follow the breaks."
    else:
        status = "inconclusive"
        decided = "The main measure's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(sit_passed)},
        "main_measure": {
            "name": "abs(forecast)-weighted mean short next-day excess return on bars with forecast < 0",
            "value": mv,
            "statistic": {"name": "t of the weighted mean, cases of one day summed", "value": tv},
            "threshold": "positive with t >= 2 to confirm; negative with t <= -2 to reject; over at least 30 case-days",
        },
        "supporting_check": {
            "name": "mean next-day excess return after breaks of >=2 down days minus after breaks of a single down day, falling calm bars",
            "value": supp_val,
            "passed": supp_pass,
        },
        "counts": {"case-days": int(case_days), "cases": int(n_cases),
                   "breaks of 2+ down days": len(g_long), "breaks of a single down day": len(g_single)},
        "decided_by": decided,
        "reading": "The t of the weighted mean uses a day-clustered standard error (weighted deviations summed per UTC day, small-sample factor G/(G-1)); case-days are the distinct UTC days with a short case having a next close in the window; the supporting check reads falling calm from the regime_trend/regime_agitation columns, defines down/up days as a close below/above the previous close, and leaves out runs that reach the window's first bar.",
    }
