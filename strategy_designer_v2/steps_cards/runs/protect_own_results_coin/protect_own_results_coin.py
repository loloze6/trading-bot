"""Protect, own results per strategy and coin (runs/PROTECT_OWN_RESULTS_COIN_RUN.md): the live portfolio with every
strategy's position on a coin halved while the sum of its own daily returns on that coin over the last 60 days, read at
the previous close, is below 0; against no protection. Sensitivity: 30 days. Also both together with keep-the-gain
(protect_keep_gain.py, given back a half): the two scales multiplied.

    VENV_PYTHON protect_own_results_coin.py [--account 538]

Writes in this folder: result.json, measures.csv, falls.csv, acts.csv.
The live portfolio's arithmetic is `Book` of runs/rise_breaks/rise_breaks.py; the measures, the falls and the
keep-the-gain scale are protect_keep_gain.py's (all imported, unchanged).
Why this cannot leak: the scale of day d reads the record's returns of days d-60 .. d-1 only (rolling sum shifted by one
day); a day's return is known at that day's close, so all of it is known at day d's previous close. The setting is
fixed in the card, not chosen on the data.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "protect_keep_gain"))
sys.path.insert(0, str(HERE.parent / "rise_breaks"))
import rise_breaks as rb  # noqa: E402  (sets the paths to pinned, backtest, sizing)
import protect_keep_gain as kg  # noqa: E402
import pinned  # noqa: E402

SPLIT = rb.SPLIT
SCALE = 0.5
SETTINGS = {"own results, 60 days": 60, "own results, 30 days (sensitivity)": 30}


def own_results_scale(B, days):
    """K: a scale per (coin-day, strategy): 1/2 on day d when the strategy's record returns on that coin over the
    calendar days d-days .. d-1 sum below 0."""
    K = pd.DataFrame(1.0, index=B.R.index, columns=B.R.columns)
    for key in B.R.columns:
        r = B.R[key].unstack("coin").asfreq("D").fillna(0.0)
        recent = r.rolling(days, min_periods=1).sum().shift(1)          # row d: days d-days .. d-1
        k = pd.DataFrame(np.where(recent < 0, SCALE, 1.0), index=r.index, columns=r.columns)
        st = k.stack(future_stack=True)
        st.index.names = ["day", "coin"]
        K[key] = st.reindex(B.R.index).fillna(1.0).to_numpy()
    return K


def main(account):
    B = rb.Book(account)
    w0 = dict(B.weights)
    p = json.loads(rb.PORTFOLIO.read_text())
    m0 = B.m.copy()
    base = B.daily(w0)
    ref = pd.read_csv(rb.DAILY, parse_dates=["day"]).set_index("day")["after measured costs"].dropna()
    j = ref.index.intersection(base.index)
    res = {"portfolio": str(rb.PORTFOLIO.relative_to(rb.REPO)), "account": account, "file_size": p["size"], "scale": SCALE,
           "reproduces_expected_range": {"days": int(len(base)), "days_common": int(len(j)),
                                         "max_abs_difference": float((base[j] - ref[j]).abs().max())}}
    print(res["reproduces_expected_range"], flush=True)
    C = rb.closes(B.coins)
    held = (B.P != 0) & B.R.notna()

    variants = {"no protection": None}
    for name, n in SETTINGS.items():
        variants[name] = own_results_scale(B, n)
    K_kg = kg.scale_frame(B, C, 1 / 2)
    variants["keep the gain alone (given back a half)"] = K_kg
    variants["both: own results 60 days x keep the gain"] = variants["own results, 60 days"] * K_kg

    rows, fall_rows, act_rows, series = [], [], [], {}
    for name, K in variants.items():
        B.m = m0
        day = B.daily(w0, K)
        wf_all = B.factors_fall(w0, K)
        wf_22 = B.factors_fall(w0, K, SPLIT)
        size = 0.40 / (2 * wf_all)
        B.m = m0 * (size / p["size"])                                    # the accepted fall: protect_keep_gain.py's way
        day_acc = B.daily(w0, K)
        B.m = m0
        series[name] = day
        row = {"variant": name, "worst fall at the factors, all years": wf_all, "size that follows": round(size, 4),
               "worst fall at the factors, 2022-26": wf_22}
        for span, sel in (("all years", slice(None)), ("2022-26", day.index >= SPLIT)):
            for k, v in kg.measures(day[sel]).items():
                row[f"{k} {span}"] = v
            row[f"yearly at the accepted fall {span}"] = kg.measures(day_acc[sel])["yearly"]
            row[f"worst fall at the accepted fall {span}"] = kg.measures(day_acc[sel])["worst_fall"]
        if K is not None:
            acts = (K < 1) & held
            late = acts.index.get_level_values("day") >= SPLIT
            row["share of held strategy-coin-days scaled down"] = round(float(acts.to_numpy().sum() / held.to_numpy().sum()), 4)
            row["share of held strategy-coin-days scaled down 2022-26"] = round(float(acts[late].to_numpy().sum() / held[late].to_numpy().sum()), 4)
            row["share of portfolio days with a scaled-down position"] = round(float(acts.any(axis=1).groupby(level="day").any().mean()), 4)
            # does a scaled-down day earn less? the record's full-size return on held days, scaled down against not
            Rh = B.R.where(held)
            for span, sel in (("all years", np.ones(len(Rh), bool)), ("2022-26", late)):
                row[f"mean record return on held days scaled down, bps, {span}"] = round(float(np.nanmean(Rh[sel].where(acts[sel]).to_numpy()) * 1e4), 2)
                row[f"mean record return on held days not scaled down, bps, {span}"] = round(float(np.nanmean(Rh[sel].where(~acts[sel]).to_numpy()) * 1e4), 2)
            for key in B.R.columns:
                act_rows.append({"variant": name, "strategy": rb.short(key), "held_days": int(held[key].sum()),
                                 "share_scaled_down": round(float(acts[key].sum() / max(held[key].sum(), 1)), 4),
                                 "share_scaled_down_2022_26": round(float(acts[key][late].sum() / max(held[key][late].sum(), 1)), 4)})
        rows.append(row)
        print(row, flush=True)
    for f in kg.falls(series["no protection"]):
        r = {"which": "the baseline's 5 deepest", **f}
        for name, s in series.items():
            r[f"depth {name}"] = kg.depth_in(s, f["peak"], f["recovered"])
        fall_rows.append(r)
    for name, s in series.items():
        if name != "no protection":
            for f in kg.falls(s):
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
