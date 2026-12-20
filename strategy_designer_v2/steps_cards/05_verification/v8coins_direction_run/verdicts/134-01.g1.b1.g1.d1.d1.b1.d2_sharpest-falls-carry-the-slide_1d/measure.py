import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20
    BAND = 2.0
    COMP = "sharp"

    def _parse(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str):
            try:
                v = json.loads(x)
                return v if isinstance(v, dict) else None
            except Exception:
                return None
        return None

    def get_comp(df, cid, key):
        flat = "debug_info.components.%s.%s" % (cid, key)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, x in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse(x)
                if not d:
                    continue
                c = d.get(cid)
                if isinstance(c, str):
                    c = _parse(c)
                if isinstance(c, dict):
                    v = c.get(key)
                    try:
                        out[i] = float(v) if v is not None else np.nan
                    except Exception:
                        pass
        return out

    def scaled_fall_from_prices(close):
        # return of the bar two days ago over std (ddof 1) of the 20 daily returns ending that day
        n = len(close)
        r = np.full(n, np.nan)
        r[1:] = close[1:] / close[:-1] - 1.0
        sd = pd.Series(r).rolling(20, min_periods=20).std(ddof=1).to_numpy()
        z = r / sd
        out = np.full(n, np.nan)
        out[2:] = z[:-2]
        return out

    def fnum(x):
        if x is None:
            return None
        try:
            x = float(x)
        except Exception:
            return None
        return None if not np.isfinite(x) else x

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    # ---------- per-coin drift ----------
    coin_mu = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        coin_mu[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (sharpness, decline, day)
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            n = len(df)
            if n == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = get_comp(df, COMP, "last_history_value")
            rec = scaled_fall_from_prices(c)
            sharp = np.where(np.isfinite(raw), raw, rec)

            # situation on active bars
            for t in range(n):
                if f[t] == 0:
                    continue
                if t < 2 or not np.isfinite(sharp[t]) or not np.isfinite(c[t]) or not np.isfinite(c[t - 2]):
                    continue  # cannot be verified inside the window
                n_active += 1
                if sharp[t] <= -2.0 and c[t] <= c[t - 2] and f[t] < 0:
                    n_agree += 1

            # bets on the short side
            ref = 0.0
            prev_short = False
            bet = np.zeros(n, dtype=bool)
            for t in range(n):
                if f[t] < 0:
                    m = -f[t]
                    if not prev_short:
                        ref = 0.0
                    if m - ref >= BAND:
                        bet[t] = True
                        ref = m
                    else:
                        ref = min(ref, m)
                    prev_short = True
                else:
                    ref = 0.0
                    prev_short = False

            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            seen = set()
            for t in np.nonzero(bet)[0]:
                cell = t // H
                if cell in seen:
                    continue
                seen.add(cell)
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                s = -sharp[t]
                mu = coin_mu.get(coin, np.nan)
                if not np.isfinite(s) or s == 0 or not np.isfinite(mu):
                    continue
                r = c[t + H] / c[t] - 1.0
                decline = -(r - mu)
                day = ts.iloc[t].strftime("%Y-%m-%d") if pd.notna(ts.iloc[t]) else "%s_%s_%d" % (coin, w, t)
                cases.append((float(s), float(decline), day))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)
    reading = ("A case is the first short bet (forecast rise of at least 2 points on the short side) in each "
               "coin-window 20-bar grid cell, with its 20-bar return from the bet bar's close inside the window; "
               "sharpness uses the recorded raw `sharp` (recomputed from prices where missing); the halves split at "
               "the median sharpness (at or above = sharper); the supporting t clusters cases by calendar day; "
               "active bars whose situation cannot be computed inside the window are left out of the check.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": fnum(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90 % of the active bars are bars where the fall two days ago is at least 2 "
                           "usual moves and the close is at or below that day's close, with a short forecast."),
            "reading": reading,
        }

    s = np.array([x[0] for x in cases], dtype=float)
    d = np.array([x[1] for x in cases], dtype=float)
    days = [x[2] for x in cases]
    N = len(cases)

    main_t = None
    main_val = None
    n_hi = n_lo = 0
    if N > 0:
        ratio = d / s
        med = np.median(s)
        hi = ratio[s >= med]
        lo = ratio[s < med]
        n_hi, n_lo = len(hi), len(lo)
        if n_hi >= 2 and n_lo >= 2:
            main_val = float(np.mean(hi) - np.mean(lo))
            tt = stats.ttest_ind(hi, lo, equal_var=False).statistic
            main_t = fnum(tt)

    sup_mean = None
    sup_t = None
    n_days = 0
    if N > 0:
        m = float(np.mean(d))
        sup_mean = m
        dfc = pd.DataFrame({"day": days, "dev": d})
        g = dfc.groupby("day")["dev"].agg(["sum", "count"])
        n_days = len(g)
        if n_days >= 2:
            e = g["sum"].to_numpy() - g["count"].to_numpy() * m
            var = (n_days / (n_days - 1.0)) * np.sum(e ** 2) / (N ** 2)
            if var > 0:
                sup_t = fnum(m / np.sqrt(var))

    sup_pass = None if sup_t is None else bool(sup_t >= 2.0)
    counts = {"cases": int(N), "cases at or above median sharpness": int(n_hi),
              "cases below median sharpness": int(n_lo), "days of cases": int(n_days)}

    if N < 30:
        status = "not observable"
        decided = "Fewer than 30 cases."
    elif n_hi < 12 or n_lo < 12:
        status = "not observable"
        decided = "Fewer than 12 cases in one of the two sharpness halves."
    elif main_t is None or sup_t is None:
        status = "inconclusive"
        decided = "A t-statistic could not be computed, so neither the confirm nor the reject rule is met."
    elif main_t >= 2.0 and sup_t >= 2.0:
        status = "confirmed"
        decided = "The main Welch t is 2 or more and the mean drift-removed decline has a t of 2 or more."
    elif main_t <= -2.0 or sup_t <= -2.0:
        status = "rejected"
        decided = ("The main Welch t is -2 or less." if main_t <= -2.0
                   else "The mean drift-removed decline over all cases has a t of -2 or less.")
    else:
        status = "inconclusive"
        decided = "The result lies between the confirm and reject rules."

    return {
        "status": status,
        "situation_check": {"agreement": fnum(agreement), "passed": passed},
        "main_measure": {
            "name": "decline per unit of sharpness, sharper half minus milder half",
            "value": fnum(main_val),
            "statistic": {"name": "Welch t", "value": main_t} if main_t is not None else None,
            "threshold": "confirm at t >= 2 (with supporting check), reject at t <= -2",
        },
        "supporting_check": {
            "name": "mean drift-removed 20-bar decline over all cases, t with same-day cases summed",
            "value": fnum(sup_mean),
            "passed": sup_pass,
            "t": sup_t,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
