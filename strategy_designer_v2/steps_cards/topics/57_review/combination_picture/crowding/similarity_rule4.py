"""Combination picture, crowding, part 4 (added after reading results.md, measure 3; runs/COMBINATION_PICTURE_CROWDING_RUN.md,
"During the run"): measure 3 again with rule 4's own correlation in place of the coin-day one. Two positions on the same
coin and day earn the coin's move, so their coin-day correlation is high for every pair (results.md, 3a: 0.77 to 0.88);
rule 4's measure (combine.shared_days_correlation: each strategy's daily return averaged over its coins, on the days of
the regimes of the boxes both are placed in, absolute value) is the one the combination uses.

Per box, coin-days with n >= 2: the mean of rule 4's correlation over the active pairs that have at least 365 such
days (combine.MIN_DAYS), bucketed; return per strategy and above its own mean. Writes similarity_rule4.md.
Why this cannot leak: finished records read after the fact, for a picture.
"""
import itertools, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
import analyse as an

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[3]
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper")); sys.path.insert(0, str(STEPS / "common"))
import combine as cb  # noqa: E402

BOXES = pd.read_csv(STEPS / "orchestration" / "combine" / "portfolios" / "v7" / "boxes.csv")


def main():
    C = pd.read_csv(HERE / "candidates.csv")
    reg = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    placed = BOXES[BOXES.in_boxes].groupby("key").regime.apply(set).to_dict()      # the regimes of each one's boxes (rule 1)
    recs = {}
    for s, k in zip(C.s, C.key):
        recs[s] = cb.coin_day_regimes(reg[k], "common")
        print("read", s, flush=True)
    corr = {}
    for i, j in itertools.combinations(C.s, 2):
        shared = placed.get(C.key[i], set()) & placed.get(C.key[j], set())
        if not shared or recs[i] is None or recs[j] is None:
            continue
        n, c = cb.shared_days_correlation(recs[i], recs[j], shared)
        if n >= cb.MIN_DAYS and not np.isnan(c):
            corr[(i, j)] = corr[(j, i)] = c
    A = pd.read_csv(HERE / "active.csv.gz", parse_dates=["day"])
    out = ["# Combination picture, crowding: measure 3 with rule 4's correlation (similarity_rule4.py)", "",
           f"Pairs of candidates placed in a common box with {cb.MIN_DAYS}+ shared days: {len(corr) // 2}.", ""]
    for label, keep in (("All 122 candidates", C.s), ("v7's 19 strategies", C.s[C.in_v7])):
        a = A[A.s.isin(set(keep))].copy()
        a["box"] = a.regime + " " + a.side
        a["own"] = a.groupby(["s", "box"]).ret.transform("mean"); a["exc"] = a.ret - a.own
        a["n"] = a.groupby(["coin", "day", "box"]).s.transform("size")
        m = a[a.n >= 2]
        sim = m.groupby(["coin", "day", "box"]).s.apply(
            lambda ss: np.mean([corr[p] for p in itertools.combinations(ss, 2) if p in corr]) if any(p in corr for p in itertools.combinations(ss, 2)) else np.nan)
        m = m.join(sim.rename("sim"), on=["coin", "day", "box"])
        rows = []
        for lo, hi, lab in [(-1, -0.5, "no pair measured")] + an.SIM:
            mm = m[m.sim.isna()] if lab == "no pair measured" else m[(m.sim >= lo) & (m.sim < hi)]
            if len(mm):
                rows.append({"mean pair correlation (rule 4)": lab, "strategy-coin-days": len(mm), "days": mm.day.nunique(),
                             "mean n": f"{mm.n.mean():.1f}", "per strategy %": an.pct(mm.ret.mean()),
                             "above own mean %": an.pct(mm.exc.mean()), "± (by day)": an.pct(an.se_by_day(mm, "exc"))})
        tri = pd.Series([corr[p] for p in itertools.combinations(sorted(set(keep)), 2) if p in corr])
        out += [f"## {label}: {len(tri)} pairs measured, mean {tri.mean():.2f}, at 0.6+: {(tri >= 0.6).sum()}\n",
                an.md(pd.DataFrame(rows)), ""]
    (HERE / "similarity_rule4.md").write_text("\n".join(out) + "\n")
    print("written similarity_rule4.md")


if __name__ == "__main__":
    main()
