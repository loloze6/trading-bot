"""The window curve, N = 90 (runs/OWN_RESULTS_WINDOW_CURVE_RUN.md): a copy of
protect_own_results_strategy/protect_own_results_strategy.py, unchanged except the window (90 days in place of the
30-day sensitivity; keep-the-gain and "both" left out; 60 days kept as the reproduction check).

Protect, own results per strategy (runs/PROTECT_OWN_RESULTS_STRATEGY_RUN.md): the live portfolio with every position
of a strategy halved while that strategy's own result over its last 60 days (sum of its daily record returns, all its
coins, read at the previous close) is below 0; against no protection. Sensitivity: 30 days. Also: with keep-the-gain
(runs/PROTECT_KEEP_GAIN_RUN.md, its setting) applied too, the scales multiplied.

    VENV_PYTHON protect_own_results_strategy.py [--account 538]

Writes in this folder: result.json, measures.csv, falls.csv, acts.csv.
Reuses, unchanged: `Book` of runs/rise_breaks/rise_breaks.py (the live portfolio, a scale per (coin-day, strategy), the
cost of a change of scale charged at the measured cost) and `scale_frame`, `measures`, `falls`, `depth_in` of
runs/protect_keep_gain/protect_keep_gain.py.
Why this cannot leak: the recent result of day d sums the strategy's record returns of days d-N..d-1, each realised at a
close at or before day d-1's close; the scale of day d is known before day d's return. The setting is fixed in the card.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "rise_breaks"))
sys.path.insert(0, str(HERE.parent / "protect_keep_gain"))
import rise_breaks as rb  # noqa: E402  (sets the paths to pinned, backtest, sizing)
import protect_keep_gain as kg  # noqa: E402
import pinned  # noqa: E402

SPLIT = rb.SPLIT
SCALE = 0.5
ACCEPTED = 0.40


def own_results(B, days_back):
    """K: per (coin-day, strategy), 1/2 on day d when the strategy's result over days d-N..d-1 is < 0; and the halved
    days per strategy (a frame: calendar day x strategy, NaN before the strategy's N-th day)."""
    K = pd.DataFrame(1.0, index=B.R.index, columns=B.R.columns)
    day_ix = B.R.index.get_level_values("day")
    states = {}
    for key in B.R.columns:
        r = B.R[key]
        first = r.dropna().index.get_level_values("day").min()
        daily = r.fillna(0.0).groupby(level="day").sum()
        daily = daily[daily.index >= first].asfreq("D").fillna(0.0)
        recent = daily.rolling(days_back, min_periods=days_back).sum().shift(1)   # days d-N .. d-1
        halved = (recent < 0).where(recent.notna())                               # NaN: not defined yet
        states[rb.short(key)] = halved
        k = np.where((halved.reindex(day_ix) == 1).to_numpy(), SCALE, 1.0)   # NaN (not defined) -> 1
        K[key] = k
    return K, pd.DataFrame(states)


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

    K60, S60 = own_results(B, 60)
    K90, S90 = own_results(B, 90)
    variants = {"no protection": (None, None), "own results 60 days (the setting)": (K60, S60),
                "own results 90 days (the window of this run)": (K90, S90)}

    rows, fall_rows, act_rows, series = [], [], [], {}
    for name, (K, S) in variants.items():
        B.m = m0
        day = B.daily(w0, K)
        wf_all = B.factors_fall(w0, K)
        wf_22 = B.factors_fall(w0, K, SPLIT)
        size = ACCEPTED / (2 * wf_all)
        B.m = m0 * (size / p["size"])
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
            later = acts.index.get_level_values("day") >= SPLIT
            row["share of held strategy-coin-days scaled down"] = round(float(acts.to_numpy().sum() / held.to_numpy().sum()), 4)
            row["share of held strategy-coin-days scaled down 2022-26"] = round(float(acts[later].to_numpy().sum() / held[later].to_numpy().sum()), 4)
            pdays = (K < 1).any(axis=1).groupby(level="day").any()
            row["share of portfolio days with a strategy scaled down"] = round(float(pdays.mean()), 4)
            row["share of portfolio days with a strategy scaled down 2022-26"] = round(float(pdays[pdays.index >= SPLIT].mean()), 4)
            for key in B.R.columns:
                a = {"variant": name, "strategy": rb.short(key), "held_coin_days": int(held[key].sum()),
                     "share_held_coin_days_scaled_down": round(float(acts[key].sum() / max(held[key].sum(), 1)), 4)}
                if S is not None:
                    s = S[rb.short(key)].dropna()
                    a["days_defined"] = int(len(s))
                    a["share_days_halved"] = round(float(s.mean()), 4)
                    a["share_days_halved_2022_26"] = round(float(s[s.index >= SPLIT].mean()), 4)
                    b = s[(s.index >= "2025-07-22") & (s.index <= "2026-05-17")]
                    a["share_days_halved_in_the_2025_26_bleed"] = round(float(b.mean()), 4)
                act_rows.append(a)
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
    res["acts"] = act_rows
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
