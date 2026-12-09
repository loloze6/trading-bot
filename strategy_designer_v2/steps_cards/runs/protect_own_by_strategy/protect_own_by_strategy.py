"""Protect, own results, one strategy at a time (runs/protect_own_by_strategy/README.md): the live portfolio with the
60-day own-results protection of runs/PROTECT_OWN_RESULTS_STRATEGY_RUN.md applied to ONE strategy (the 14 others at full
size), for each of the 15 strategies; against no protection and against all 15 protected.

    VENV_PYTHON protect_own_by_strategy.py [--account 538]

Writes in this folder: by_strategy.csv, summary.json.
Reuses, unchanged: `own_results` of runs/protect_own_results_strategy/protect_own_results_strategy.py (the halving
rule), `Book` of runs/rise_breaks/rise_breaks.py, `measures` of runs/protect_keep_gain/protect_keep_gain.py; the measures
are computed as that run's `main` computes them.
Why this cannot leak: the same rule as the parent run (the recent result of day d sums days d-60..d-1, known at day
d-1's close); nothing new is read. The split by strategy is a reading, not a choice of setting.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "protect_own_results_strategy"))
import protect_own_results_strategy as po  # noqa: E402  (sets the paths of rise_breaks, protect_keep_gain, pinned)
rb, kg, pinned = po.rb, po.kg, po.pinned
SPLIT, ACCEPTED, N = po.SPLIT, po.ACCEPTED, 60
SPANS = ("all years", "2022-26")


def measure(B, w0, m0, file_size, K):
    """The parent run's measures for one scale frame K (None: no protection)."""
    B.m = m0
    day = B.daily(w0, K)
    wf_all = B.factors_fall(w0, K)
    wf_22 = B.factors_fall(w0, K, SPLIT)
    size = ACCEPTED / (2 * wf_all)
    B.m = m0 * (size / file_size)
    day_acc = B.daily(w0, K)
    B.m = m0
    out = {"worst fall at the factors all years": round(wf_all, 4), "worst fall at the factors 2022-26": round(wf_22, 4),
           "size that follows": round(size, 4)}
    for span, sel in (("all years", slice(None)), ("2022-26", day.index >= SPLIT)):
        mm = kg.measures(day[sel])
        out[f"calmar {span}"] = mm["calmar"]
        out[f"yearly {span}"] = mm["yearly"]
        out[f"worst fall {span}"] = mm["worst_fall"]
        out[f"yearly at the accepted fall {span}"] = kg.measures(day_acc[sel])["yearly"]
    return out


def main(account):
    B = rb.Book(account)
    w0 = dict(B.weights)
    file_size = json.loads(rb.PORTFOLIO.read_text())["size"]
    m0 = B.m.copy()
    K60, S60 = po.own_results(B, N)
    held = (B.P != 0) & B.R.notna()
    later = B.R.index.get_level_values("day") >= SPLIT
    w = pd.Series(w0).reindex(B.R.columns).fillna(0.0)
    have = B.R.notna()
    keep = (have & (w > 0)).any(axis=1)
    n_rows = keep.groupby(level="day").sum()                      # coins the portfolio averages over that day

    base = measure(B, w0, m0, file_size, None)
    allp = measure(B, w0, m0, file_size, K60)
    print("baseline", base, "\nall 15", allp, flush=True)
    rows = []
    for key in B.R.columns:
        name = rb.short(key)
        K = pd.DataFrame(1.0, index=B.R.index, columns=B.R.columns)
        K[key] = K60[key]
        r = {"strategy": name, "weight": round(float(w[key]), 4)}
        mm = measure(B, w0, m0, file_size, K)
        for k, v in mm.items():
            r[k] = v
            r[f"change {k}"] = round(v - base[k], 4)
        acts = (K[key] < 1) & held[key]
        r["share of held coin-days halved all years"] = round(float(acts.sum() / held[key].sum()), 4)
        r["share of held coin-days halved 2022-26"] = round(float(acts[later].sum() / held[key][later].sum()), 4)
        # the strategy's own part of the portfolio's daily return, at full size, before costs (mean over coins as the
        # portfolio averages them), on the days it would be halved against the days it would not (from its 60th day)
        part = (B.R[key].fillna(0.0) * w[key] * pd.Series(B.m, index=B.R.index)).where(keep, 0.0).groupby(level="day").sum() / n_rows
        s = S60[name].dropna()
        part = part.reindex(s.index).fillna(0.0)
        for span, sel in (("all years", slice(None)), ("2022-26", s.index >= SPLIT)):
            ss, pp = s[sel], part[sel]
            r[f"own part, yearly rate, halved days {span}"] = round(float(pp[ss == 1].mean() * 365), 4)
            r[f"own part, yearly rate, full days {span}"] = round(float(pp[ss == 0].mean() * 365), 4)
            r[f"share of days halved {span}"] = round(float(ss.mean()), 4)
        rows.append(r)
        print(name, {k: r[k] for k in ("change calmar all years", "change calmar 2022-26")}, flush=True)

    df = pd.DataFrame(rows)
    df.to_csv(HERE / "by_strategy.csv", index=False)
    summary = {"baseline": base, "all 15 protected": allp, "spans": {}}
    for span in SPANS:
        g = df[f"change calmar {span}"]
        total = allp[f"calmar {span}"] - base[f"calmar {span}"]
        top = df.nlargest(3, f"change calmar {span}")
        summary["spans"][span] = {
            "all-strategies calmar gain": round(total, 4),
            "sum of the 15 single-strategy gains": round(float(g.sum()), 4),
            "strategies raising calmar": int((g > 0).sum()),
            "top 3": list(top.strategy), "top 3 gain": round(float(top[f"change calmar {span}"].sum()), 4),
            "top 3 share of the all-strategies gain": round(float(top[f"change calmar {span}"].sum() / total), 4),
            "top 1 share of the all-strategies gain": round(float(top[f"change calmar {span}"].iloc[0] / total), 4),
            "strategies whose own part is lower on halved days than on full days": int((df[f"own part, yearly rate, halved days {span}"] < df[f"own part, yearly rate, full days {span}"]).sum()),
            "sum of the 15 changes of the worst fall at the factors": round(float(df[f"change worst fall at the factors {span}"].sum()), 4),
            "all-strategies change of the worst fall at the factors": round(allp[f"worst fall at the factors {span}"] - base[f"worst fall at the factors {span}"], 4),
            "sum of the 15 changes of the yearly at the accepted fall": round(float(df[f"change yearly at the accepted fall {span}"].sum()), 4),
            "all-strategies change of the yearly at the accepted fall": round(allp[f"yearly at the accepted fall {span}"] - base[f"yearly at the accepted fall {span}"], 4),
        }
    both = (df["change calmar all years"] > 0) & (df["change calmar 2022-26"] > 0)
    summary["strategies raising calmar on both spans"] = int(both.sum())
    summary["strategies raising calmar on both spans, names"] = list(df.strategy[both])
    (HERE / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    pinned.ensure()
    a = argparse.ArgumentParser()
    a.add_argument("--account", type=float, default=538)
    a.add_argument("--python")
    x = a.parse_args()
    main(x.account)
