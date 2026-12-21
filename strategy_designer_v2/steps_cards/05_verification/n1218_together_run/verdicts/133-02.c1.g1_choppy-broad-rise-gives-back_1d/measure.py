import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_DAYS = 30
    LHV = "debug_info.components.broad_share.last_history_value"

    def other_up_share_from_prices(df):
        """Share of the other coins with close[t] > close[t-3], over the other coins that have both closes."""
        ks = []
        for c in df.columns:
            if c.startswith("other_close_"):
                try:
                    ks.append(int(c[len("other_close_"):]))
                except ValueError:
                    pass
        if not ks:
            return pd.Series(np.nan, index=df.index)
        ups = []
        valids = []
        for k in sorted(ks):
            oc = pd.to_numeric(df["other_close_%d" % k], errors="coerce")
            prev = oc.shift(3)
            valid = oc.notna() & prev.notna()
            up = (oc > prev) & valid
            ups.append(up.astype(float))
            valids.append(valid.astype(float))
        n_up = sum(ups)
        n_valid = sum(valids)
        share = n_up / n_valid.replace(0, np.nan)
        return share

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0

    # ---------- 2. cases ----------
    case_rows = []  # (day, excess, abs_forecast)

    for coin, wins in bars.items():
        # normal drift: mean 5-bar return over all windows, non-overlapping grid
        drift_rets = []
        for w, df in wins.items():
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            n = len(close)
            for p in range(0, n - H, H):
                c0, c1 = close[p], close[p + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    drift_rets.append(c1 / c0 - 1.0)
        drift = float(np.mean(drift_rets)) if drift_rets else np.nan

        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close_s = pd.to_numeric(df["close"], errors="coerce")
            close = close_s.to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            n = len(df)

            # --- situation per bar ---
            coin_ret3 = (close_s / close_s.shift(3) - 1.0).to_numpy(dtype=float)
            share_px = other_up_share_from_prices(df).to_numpy(dtype=float)
            if LHV in df.columns:
                lhv = pd.to_numeric(df[LHV], errors="coerce").to_numpy(dtype=float)
            else:
                lhv = np.full(n, np.nan)
            for i in range(n):
                if fc[i] == 0:
                    continue
                # others-up condition: recorded centred share (share - 0.5) where present, else prices
                if np.isfinite(lhv[i]):
                    others_ok = lhv[i] > 0
                    others_known = True
                elif np.isfinite(share_px[i]):
                    others_ok = share_px[i] > 0.5
                    others_known = True
                else:
                    others_known = False
                    others_ok = False
                coin_known = np.isfinite(coin_ret3[i])
                if not (coin_known and others_known):
                    n_active_uncomputable += 1
                    continue
                n_active += 1
                if coin_ret3[i] > 0 and others_ok and fc[i] < 0:
                    n_agree += 1

            # --- bets on the short side (holding-period definition) ---
            ref = 0.0
            side = 0
            bet_bars = []
            for i in range(n):
                f = fc[i]
                s = int(np.sign(f))
                if s == 0:
                    side = 0
                    ref = 0.0
                    continue
                if s != side:
                    side = s
                    ref = 0.0
                mag = abs(f)
                if mag - ref >= BAND:
                    if s < 0:
                        bet_bars.append(i)
                    ref = mag
                else:
                    ref = min(ref, mag)

            # once per non-overlapping 5-bar grid cell (first bet in the cell)
            seen_cells = set()
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            for i in bet_bars:
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0 and np.isfinite(drift)):
                    continue
                r = c1 / c0 - 1.0
                excess = -(r - drift)  # signed by the short side
                if pd.isna(ts.iloc[i]):
                    continue
                day = ts.iloc[i].floor("D")
                case_rows.append((day, float(excess), float(abs(fc[i]))))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading_base = (
        "Bets are short-side forecast moves of >= 2 points from the least-short level since the last bet "
        "(reset at flat or side change), first bet per 5-bar grid cell from each window's first row, cases "
        "without 5 bars left in the window dropped; the t clusters deviations by UTC day; the supporting split "
        "puts |forecast| above the median in the larger half and at or below it in the smaller, passing when the "
        "difference is above 0; in the situation check the others-up share uses the recorded broad_share raw value "
        "where present, else the other coins' closes, and active bars lacking 3 bars of history are left out."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active),
                       "active bars without 3-bar history": int(n_active_uncomputable)},
            "decided_by": ("Fewer than 90 % of the active bars are short bars where the coin's 3-day return is above 0 "
                           "and more than half of the other coins rose over 3 days, so the forecast does not do what "
                           "the plan's Fidelity states."),
            "reading": reading_base,
        }

    # ---------- main measure ----------
    cdf = pd.DataFrame(case_rows, columns=["day", "x", "absf"])
    N = len(cdf)
    G = int(cdf["day"].nunique()) if N else 0

    mean = float(cdf["x"].mean()) if N else None
    t_main = None
    if N >= 2 and G >= 2:
        dev = cdf["x"] - mean
        D = dev.groupby(cdf["day"]).sum().to_numpy(dtype=float)
        var = (G / (G - 1.0)) * float(np.sum(D ** 2)) / (N ** 2)
        se = np.sqrt(var)
        t_main = float(mean / se) if se > 0 else None

    # ---------- supporting check ----------
    sup_val = None
    sup_t = None
    sup_pass = None
    if N >= 2:
        med = float(cdf["absf"].median())
        big = cdf.loc[cdf["absf"] > med, "x"].to_numpy(dtype=float)
        small = cdf.loc[cdf["absf"] <= med, "x"].to_numpy(dtype=float)
        if len(big) >= 1 and len(small) >= 1:
            sup_val = float(big.mean() - small.mean())
            sup_pass = bool(sup_val > 0)
            if len(big) >= 2 and len(small) >= 2:
                tt = stats.ttest_ind(big, small, equal_var=False)
                if np.isfinite(tt.statistic):
                    sup_t = float(tt.statistic)

    counts = {"independent case-days": G, "cases": int(N)}

    if G < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 independent case-days, the plan's minimum, so the data could not show the idea."
    elif mean is not None and t_main is not None and mean > 0 and t_main >= 2:
        if sup_pass:
            status = "confirmed"
            decided = ("The main mean is above 0 with t >= 2 and the larger-|forecast| half beats the smaller half "
                       "(difference above 0): the confirm rule.")
        else:
            status = "inconclusive"
            decided = ("The main mean is above 0 with t >= 2 but the supporting check's difference is not above 0: "
                       "a confirm-strength result with a failed check is inconclusive.")
    elif mean is not None and t_main is not None and mean < 0 and t_main <= -2:
        status = "rejected"
        decided = "The main mean is below 0 with t <= -2: the reject rule (the coin outperforms its drift after a broad rise)."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2 (or cannot be computed): the inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": "mean signed 5-bar excess return over the coin's drift, short side",
            "value": mean,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": t_main}
                          if t_main is not None else None),
            "threshold": "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 30 independent case-days",
        },
        "supporting_check": {
            "name": "larger-|forecast| half minus smaller half, mean signed excess (Welch t %s)"
                    % ("n/a" if sup_t is None else "%.3f" % sup_t),
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
