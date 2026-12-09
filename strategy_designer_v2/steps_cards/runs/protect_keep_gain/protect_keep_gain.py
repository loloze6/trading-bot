"""Protect, keep the gain (runs/PROTECT_KEEP_GAIN_RUN.md): the live portfolio with every strategy's position on a coin
halved once it has given back half of its best gain (best gain >= the coin's 20-day daily volatility), until the
position ends, changes sign or makes a new best close; against no protection. Sensitivity: given back a third.

    VENV_PYTHON protect_keep_gain.py [--account 538]

Writes in this folder: result.json, measures.csv, falls.csv, acts.csv.
The live portfolio's arithmetic is `Book` of runs/rise_breaks/rise_breaks.py (imported, unchanged): a scale per
(coin-day, strategy), the cost of a change of scale charged at the measured cost.
Why this cannot leak: the state after close t reads the coin's daily closes up to t (bar t, labelled by its open, closes
at 23:59:59 UTC of day t) and the record's position held at close t (`prev_pos` of day t+1, decided by the strategy
from data up to t); the scale of day d is the state after close d-1, known before day d's return. The setting is fixed
in the card, not chosen on the data.
"""
import argparse, json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "rise_breaks"))
import rise_breaks as rb  # noqa: E402  (sets the paths to pinned, backtest, sizing)
import pinned  # noqa: E402

SPLIT = rb.SPLIT
SCALE = 0.5
VOL_DAYS = 20
ACCEPTED = 0.40
SETTINGS = {"given back a half": 1 / 2, "given back a third (sensitivity)": 1 / 3}


def halved_states(pos_close, C, vol, give_back):
    """Per day t (rows) and coin (columns): True when the position held at close t is halved after that close."""
    days, coins = pos_close.index, pos_close.columns
    S = np.sign(pos_close.to_numpy())
    Cv = C.reindex(index=days, columns=coins).to_numpy()
    Vv = vol.reindex(index=days, columns=coins).to_numpy()
    n = len(coins)
    out = np.zeros(S.shape, dtype=bool)
    prev_s = np.zeros(n)
    entry = np.full(n, np.nan)
    best = np.full(n, np.nan)
    halved = np.zeros(n, dtype=bool)
    for i in range(len(days)):
        s, c, v = S[i], Cv[i], Vv[i]
        held = s != 0
        opened = held & (s != prev_s)
        cont = held & ~opened
        entry = np.where(opened, c, np.where(held, entry, np.nan))
        gain = s * (c / entry - 1)                                  # NaN when the close is missing
        known = cont & np.isfinite(gain)
        new_best = known & (gain > best)
        best = np.where(opened, 0.0, np.where(known, np.fmax(best, gain), np.where(held, best, np.nan)))
        trig = known & (best >= v) & (gain <= (1 - give_back) * best)   # v NaN -> False
        halved = np.where(held, trig | (cont & halved & ~new_best), False)
        out[i] = halved
        prev_s = s
    return pd.DataFrame(out, index=days, columns=coins)


def scale_frame(B, C, give_back):
    """K: a scale per (coin-day, strategy): 1/2 on day d when halved after close d-1."""
    vol = C.pct_change(fill_method=None).rolling(VOL_DAYS, min_periods=VOL_DAYS).std()
    K = pd.DataFrame(1.0, index=B.R.index, columns=B.R.columns)
    for key in B.R.columns:
        Pw = B.P[key].unstack("coin").asfreq("D").fillna(0.0)
        Pw.columns = Pw.columns.str[:-3]
        pos_close = Pw.shift(-1).fillna(0.0)                       # position held at close t = prev_pos of day t+1
        h = halved_states(pos_close, C, vol, give_back)
        k = pd.DataFrame(np.where(h.shift(1, fill_value=False), SCALE, 1.0), index=h.index, columns=[c + "USD" for c in h.columns])
        st = k.stack(future_stack=True)
        st.index.names = ["day", "coin"]
        K[key] = st.reindex(B.R.index).fillna(1.0).to_numpy()
    return K


def measures(day):
    eq = (1 + day).cumprod()
    yearly = float(eq.iloc[-1] ** (365 / len(day)) - 1)
    wf = float((1 - eq / eq.cummax()).max())
    sharpe = float(day.mean() / day.std() * math.sqrt(365))
    return {"yearly": round(yearly, 4), "worst_fall": round(wf, 4), "calmar": round(yearly / wf, 3), "sharpe": round(sharpe, 3)}


def falls(day, n=5):
    """The n deepest separate falls: peak day, trough day, recovery day (or None), depth."""
    eq = (1 + day).cumprod()
    peak = eq.cummax()
    dd = 1 - eq / peak
    out, start = [], None
    for t, v in dd.items():
        if v > 0 and start is None:
            start = t
        if v == 0 and start is not None:
            seg = dd[start:t]
            out.append((start, seg.idxmax(), t, float(seg.max())))
            start = None
    if start is not None:
        seg = dd[start:]
        out.append((start, seg.idxmax(), None, float(seg.max())))
    out.sort(key=lambda x: -x[3])
    # the peak is the day before the first day under water
    return [{"peak": str((pd.Timestamp(s) - pd.Timedelta(days=1)).date()), "trough": str(tr.date()), "recovered": None if r is None else str(r.date()),
             "depth": round(d, 4)} for s, tr, r, d in out[:n]]


def depth_in(day, start, end):
    seg = day[(day.index > pd.Timestamp(start)) & ((day.index <= pd.Timestamp(end)) if end else True)]
    eq = (1 + seg).cumprod()
    return round(float((1 - eq / np.maximum(eq.cummax(), 1.0)).max()), 4)


def main(account):
    B = rb.Book(account)
    w0 = dict(B.weights)
    p = json.loads(rb.PORTFOLIO.read_text())
    m0 = B.m.copy()
    base = B.daily(w0)
    ref = pd.read_csv(rb.DAILY, parse_dates=["day"]).set_index("day")["after measured costs"].dropna()
    j = ref.index.intersection(base.index)
    res = {"portfolio": str(rb.PORTFOLIO.relative_to(rb.REPO)), "account": account, "file_size": p["size"], "scale": SCALE,
           "vol_days": VOL_DAYS, "reproduces_expected_range": {"days": int(len(base)), "days_common": int(len(j)),
                                                               "max_abs_difference": float((base[j] - ref[j]).abs().max())}}
    print(res["reproduces_expected_range"], flush=True)
    C = rb.closes(B.coins)
    held = (B.P != 0) & B.R.notna()

    variants = {"no protection": None}
    for name, g in SETTINGS.items():
        variants[name] = scale_frame(B, C, g)

    rows, fall_rows, act_rows, series = [], [], [], {}
    for name, K in variants.items():
        B.m = m0
        day = B.daily(w0, K)
        wf_all = B.factors_fall(w0, K)
        wf_22 = B.factors_fall(w0, K, SPLIT)
        size = 0.40 / (2 * wf_all)
        B.m = m0 * (size / p["size"])
        day_acc = B.daily(w0, K)
        B.m = m0
        series[name] = day
        row = {"variant": name, "worst fall at the factors, all years": wf_all, "size that follows": round(size, 4),
               "worst fall at the factors, 2022-26": wf_22}
        for span, sel in (("all years", slice(None)), ("2022-26", day.index >= SPLIT)):
            for k, v in measures(day[sel]).items():
                row[f"{k} {span}"] = v
            row[f"yearly at the accepted fall {span}"] = measures(day_acc[sel])["yearly"]
            row[f"worst fall at the accepted fall {span}"] = measures(day_acc[sel])["worst_fall"]
        if K is not None:
            acts = (K < 1) & held
            row["share of held strategy-coin-days halved"] = round(float(acts.to_numpy().sum() / held.to_numpy().sum()), 4)
            row["share of held strategy-coin-days halved 2022-26"] = round(float(acts[acts.index.get_level_values("day") >= SPLIT].to_numpy().sum()
                                                                                / held[held.index.get_level_values("day") >= SPLIT].to_numpy().sum()), 4)
            row["share of portfolio days with a halved position"] = round(float(acts.any(axis=1).groupby(level="day").any().mean()), 4)
            for key in B.R.columns:
                act_rows.append({"variant": name, "strategy": rb.short(key), "held_days": int(held[key].sum()),
                                 "share_halved": round(float(acts[key].sum() / max(held[key].sum(), 1)), 4)})
        rows.append(row)
        print(row, flush=True)
    base_falls = falls(series["no protection"])
    for f in base_falls:
        r = {"which": "the baseline's 5 deepest", **f}
        for name, s in series.items():
            r[f"depth {name}"] = depth_in(s, f["peak"], f["recovered"])
        fall_rows.append(r)
    for name, s in series.items():
        if name != "no protection":
            for f in falls(s):
                fall_rows.append({"which": f"{name}: its own 5 deepest", **f})
    res["measures"] = rows
    res["falls"] = fall_rows
    pd.DataFrame(rows).to_csv(HERE / "measures.csv", index=False)
    pd.DataFrame(fall_rows).to_csv(HERE / "falls.csv", index=False)
    pd.DataFrame(act_rows).to_csv(HERE / "acts.csv", index=False)
    (HERE / "result.json").write_text(json.dumps(res, indent=1, default=str) + "\n")


if __name__ == "__main__":
    pinned.ensure()
    a = argparse.ArgumentParser()
    a.add_argument("--account", type=float, default=538)
    a.add_argument("--python")
    x = a.parse_args()
    main(x.account)
