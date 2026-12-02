"""Combination picture, crowding, part 3 (added after reading results.md; runs/COMBINATION_PICTURE_CROWDING_RUN.md,
"During the run"): is the rise of profit with n a signal of the coin-day, or the period?

For each box-coin-day: the coin's move over the day the positions earn, signed by the box's side ("the coin's move in
the box's direction": +move for long, -move for short); the same with the mean of its coin and calendar year removed
(so that "more strategies long in a bull year" is taken out); and what the strategies earn beyond it (per strategy
return minus the coin's move in its direction). By n bucket, and n by year.
Writes control.md. Why this cannot leak: finished records and closes read after the fact, for a picture.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import analyse as an

HERE = Path(__file__).resolve().parent


def table(A, moves, label):
    A = A.copy()
    A["box"] = A.regime + " " + A.side
    A["n"] = A.groupby(["coin", "day", "box"]).s.transform("size")
    A = A.merge(moves, on=["coin", "day"], how="left").dropna(subset=["move"])
    A["dir"] = np.where(A.side == "long", A.move, -A.move)
    A["year"] = A.day.dt.year
    G = A.groupby(["coin", "day", "box"]).agg(n=("s", "size"), dir=("dir", "first"), year=("year", "first"),
                                               per=("ret", "mean")).reset_index()
    G["dir_net"] = G.dir - G.groupby(["coin", "year", "box"]).dir.transform("mean")
    G["beyond"] = G.per - G.dir
    G["nb"] = G.n.map(an.bucket)
    rows = []
    for _, _, lab in an.BUCKETS:
        g = G[G.nb == lab]
        if len(g):
            rows.append({"n": lab, "box-coin-days": len(g), "coin's move in the box's direction %": an.pct(g.dir.mean()),
                         "±": an.pct(an.se_by_day(g, "dir")), "same, its coin-year's mean removed %": an.pct(g.dir_net.mean()),
                         "± ": an.pct(an.se_by_day(g, "dir_net")), "strategies earn beyond the coin's move %": an.pct(g.beyond.mean()),
                         "±  ": an.pct(an.se_by_day(g, "beyond"))})
    yr = []
    lo_hi = [("n = 1", G.n == 1), ("n 2-3", G.n.between(2, 3)), ("n 4-9", G.n.between(4, 9)), ("n 10+", G.n >= 10)]
    for y, g in G.groupby("year"):
        row = {"year": y, "box-coin-days": len(g)}
        for name, m in lo_hi:
            gg = g[m.loc[g.index]]
            row[f"{name}: coin-days"] = len(gg)
            row[f"{name}: combination %"] = an.pct(gg.per.mean()) if len(gg) >= 30 else ""
        yr.append(row)
    return "\n".join([f"## {label}\n", "### By n: the coin's move, and what the strategies earn beyond it\n",
                      an.md(pd.DataFrame(rows)), "", "### By year: the combination's mean return per box-coin-day, by n (cells under 30 coin-days left blank)\n",
                      an.md(pd.DataFrame(yr)), ""])


def main():
    A = pd.read_csv(HERE / "active.csv.gz", parse_dates=["day"])
    C = pd.read_csv(HERE / "candidates.csv")
    moves = an.coin_moves(sorted(A.coin.unique()))
    out = ["# Combination picture, crowding: the control by the coin's move and the year (control.py)", ""]
    for label, keep in (("All 122 candidates", C.s), ("Confirmed and paying candidates", C.s[C.confirmed_paying]), ("v7's 19 strategies", C.s[C.in_v7])):
        out.append(table(A[A.s.isin(set(keep))], moves, label))
    (HERE / "control.md").write_text("\n".join(out) + "\n")
    print("written control.md")


if __name__ == "__main__":
    main()
