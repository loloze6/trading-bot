import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.range_multiple.last_history_value"
    MIN_CASES = 30

    # ---------- 1. Situation check ----------
    # Fidelity: the situation is the day's range multiple (1-day high-low range over the
    # 20-day mean range, today included), graded across its whole scale, on the long side.
    # The raw multiple is always positive, so the situation holds on every bar where it
    # exists and is > 0. The expected sign of the forecast is + (long).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            hi = pd.to_numeric(d["high"], errors="coerce")
            lo = pd.to_numeric(d["low"], errors="coerce")
            rng = hi - lo
            recomputed = rng / rng.rolling(20, min_periods=20).mean()
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            situ = raw.notna() & np.isfinite(raw) & (raw > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean 5-bar excess return, top third minus bottom third of forecast (choppy calm, grid)"
    threshold = "difference > 0 with Welch t >= 2 to confirm; difference < 0 with Welch t <= -2 to reject"
    reading = ("Terciles are taken by rank over the pooled regime grid cases with a forward return "
               "(sorted by forecast, ties broken by coin, window and time; bottom and top floor(n/3) cases), "
               "and the coin's mean 5-bar return is taken on the non-overlapping grid of all its windows' bars.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars with a positive range "
                           "multiple on the long side, which the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    coin_means = {}
    for coin, wins in bars.items():
        all_rets = []
        for w in sorted(wins.keys(), key=lambda s: int(''.join(ch for ch in str(s) if ch.isdigit()) or 0)):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            rt = d["regime_trend"].astype(str).str.strip().str.lower().values
            ra = d["regime_agitation"].astype(str).str.strip().str.lower().values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if rt[i] == "choppy" and ra[i] == "calm" and np.isfinite(fc[i]):
                    rows.append({"coin": coin, "window": str(w), "pos": i,
                                 "forecast": float(fc[i]), "ret": float(r)})
        coin_means[coin] = float(np.mean(all_rets)) if len(all_rets) > 0 else np.nan

    cases = pd.DataFrame(rows, columns=["coin", "window", "pos", "forecast", "ret"])
    if len(cases) > 0:
        cases["excess"] = cases["ret"] - cases["coin"].map(coin_means)
        cases = cases[np.isfinite(cases["excess"])]
    else:
        cases["excess"] = []

    N = len(cases)
    k = N // 3
    if k > 0:
        cs = cases.sort_values(["forecast", "coin", "window", "pos"], kind="mergesort").reset_index(drop=True)
        bottom = cs.iloc[:k]["excess"].values
        top = cs.iloc[N - k:]["excess"].values
    else:
        bottom = np.array([])
        top = np.array([])

    counts = {"grid cases in the regime": int(N),
              "grid cases in the top third": int(len(top)),
              "grid cases in the bottom third": int(len(bottom))}

    diff = None
    t = None
    if len(top) >= 2 and len(bottom) >= 2:
        diff = float(np.mean(top) - np.mean(bottom))
        tt = stats.ttest_ind(top, bottom, equal_var=False)
        t = float(tt.statistic) if np.isfinite(tt.statistic) else None

    rho = None
    if N >= 3:
        r_s = stats.spearmanr(cases["forecast"].values, cases["excess"].values)
        rv = float(r_s.correlation) if hasattr(r_s, "correlation") else float(r_s[0])
        rho = rv if np.isfinite(rv) else None
    sup_pass = (rho is not None and rho > 0) if rho is not None else None

    main = {"name": main_name, "value": diff,
            "statistic": ({"name": "Welch t", "value": t} if t is not None else None),
            "threshold": threshold}
    sup = {"name": "Spearman correlation of forecast with 5-bar excess return, all regime grid cases",
           "value": rho, "passed": sup_pass}

    if len(top) < MIN_CASES or len(bottom) < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 30 grid cases in the top or the bottom third of forecast, the plan's minimum count."
    elif diff is not None and t is not None and diff > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Top-minus-bottom difference > 0 with Welch t >= 2 and Spearman correlation above 0 (confirm rule)."
    elif diff is not None and t is not None and diff < 0 and t <= -2:
        status = "rejected"
        decided = "Top-minus-bottom difference < 0 with Welch t <= -2 (reject rule)."
    elif t is not None and t >= 2:
        status = "inconclusive"
        decided = "Welch t >= 2 but the Spearman correlation is not above 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "Welch t between -2 and 2 (or undefined), meeting neither confirm nor reject (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
