import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.scaled_rise.last_history_value"
    THRESH = "weighted mean short-direction excess next-bar return > 0 with t >= 2 (confirm), < 0 with t <= -2 (reject), plus Spearman rho > 0 for confirm; at least 100 distinct case-days"
    MAIN_NAME = "|forecast|-weighted mean short-direction next-bar return minus coin mean daily return"

    # ---------- 1. Situation check: one-day rise -> short ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            price_rise = close / close.shift(1) - 1.0  # inside the window only
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # the situation: the raw scaled rise > 0 where recorded, else the day's price rise > 0
            rise = pd.Series(np.where(raw.notna(), raw > 0, price_rise > 0), index=df.index)
            rise = rise & (raw.notna() | price_rise.notna())
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & rise & (fc < 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": MAIN_NAME, "value": None, "statistic": None, "threshold": THRESH},
            "supporting_check": None,
            "counts": {"distinct case-days": None, "active bars": int(n_active)},
            "decided_by": ("No active (non-zero forecast) bars in the record." if n_active == 0 else
                           "Fewer than 90% of non-zero-forecast bars are one-day-rise bars with a short (negative) forecast, "
                           "so the config does not do what the plan's Fidelity says."),
            "reading": "The situation is a positive raw scaled rise (or the day's close-to-close rise where the raw value is not recorded), on the short side.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        # coin's mean daily return over all windows together (returns inside windows only)
        all_r = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            nxt = close.shift(-1) / close - 1.0
            all_r.append(nxt.dropna().values)
            prepared.append((df, nxt))
        if not prepared:
            continue
        allr = np.concatenate(all_r) if all_r else np.array([])
        if allr.size == 0:
            continue
        mu = float(np.mean(allr))
        for df, nxt in prepared:
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            in_reg = (df["regime_trend"].astype(str) == "falling") & (df["regime_agitation"].astype(str) == "agitated")
            case = in_reg & (fc < 0) & nxt.notna() & fc.notna()
            if not case.any():
                continue
            ts = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            sub = pd.DataFrame({
                "day": ts[case].values,
                "w": np.abs(fc[case].values.astype(float)),
                "x": -(nxt[case].values.astype(float) - mu),
            })
            rows.append(sub)

    if rows:
        cases = pd.concat(rows, ignore_index=True)
    else:
        cases = pd.DataFrame(columns=["day", "w", "x"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_w = None
    t_val = None
    rho = None
    if n_cases > 0 and cases["w"].sum() > 0:
        W = float(cases["w"].sum())
        mean_w = float((cases["w"] * cases["x"]).sum() / W)
        g = cases.assign(wx=cases["w"] * cases["x"]).groupby("day")[["wx", "w"]].sum()
        e = g["wx"].values - mean_w * g["w"].values  # day-summed deviations
        n = len(e)
        if n > 1:
            se = np.sqrt(n / (n - 1) * np.sum(e ** 2)) / W
            t_val = float(mean_w / se) if se > 0 else None
    if n_cases > 2 and cases["w"].nunique() > 1 and cases["x"].nunique() > 1:
        r, _ = stats.spearmanr(cases["w"].values, cases["x"].values)
        rho = float(r) if np.isfinite(r) else None

    sup_pass = None if rho is None else bool(rho > 0)

    if n_days < 100:
        status = "not observable"
        decided = f"Fewer than 100 distinct case-days ({n_days}), the plan's minimum count."
    elif t_val is None or mean_w is None:
        status = "inconclusive"
        decided = "The t of the weighted mean could not be computed, which meets neither the confirm nor the reject rule."
    elif mean_w > 0 and t_val >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The weighted mean short-direction excess return is above 0 with t >= 2 and the rank correlation is above 0."
    elif mean_w < 0 and t_val <= -2:
        status = "rejected"
        decided = "The weighted mean short-direction excess return is below 0 with t <= -2."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the rank correlation is at or below 0 (or not computable), which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": MAIN_NAME,
            "value": mean_w,
            "statistic": None if t_val is None else {"name": "t of the weighted mean, cases of a day summed into one", "value": t_val},
            "threshold": THRESH,
        },
        "supporting_check": {"name": "Spearman rho between |forecast| and short-direction excess next-bar return over cases",
                             "value": rho, "passed": sup_pass},
        "counts": {"distinct case-days": n_days, "cases": n_cases},
        "decided_by": decided,
        "reading": ("Cases are bars with regime_trend 'falling', regime_agitation 'agitated' and forecast < 0 whose next close is in the same window; "
                    "the weighted mean is sum(|f|*x)/sum(|f|) over all cases and its t uses a day-clustered standard error "
                    "(each day's weighted deviations summed into one), while the Spearman correlation is taken over individual cases."),
    }
