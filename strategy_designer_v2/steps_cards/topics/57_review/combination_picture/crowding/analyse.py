"""Combination picture, crowding (runs/COMBINATION_PICTURE_CROWDING_RUN.md), part 2: measures 1 to 4 from
active.csv.gz (extract.py). Writes results.md (the tables, for all 122 candidates and for v7's 19).

  VENV_PYTHON topics/57_review/combination_picture/crowding/analyse.py

Returns are in % per coin-day (0.10 = a tenth of one percent). A standard error is "by day": the coin-days of a cell
averaged per day first, then the spread of those daily means / sqrt(days).
Why this cannot leak: finished records read after the fact; the coin's move is read after the fact, for the control only.
"""
import itertools
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[5] / "trading-bot" / "local_data"
BUCKETS = [(1, 1, "1"), (2, 2, "2"), (3, 3, "3"), (4, 5, "4-5"), (6, 9, "6-9"), (10, 10 ** 6, "10+")]
SIM = [(-2, 0.2, "under 0.2"), (0.2, 0.4, "0.2-0.4"), (0.4, 0.6, "0.4-0.6"), (0.6, 2, "0.6+")]


def bucket(n):
    return next(lab for lo, hi, lab in BUCKETS if lo <= n <= hi)


def se_by_day(df, col):
    d = df.groupby("day")[col].mean()
    return d.std() / np.sqrt(len(d)) if len(d) > 1 else np.nan


def pct(x, k=3):
    return "" if pd.isna(x) else f"{100 * x:.{k}f}"


def md(df):
    cols = list(df.columns)
    return "\n".join(["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)] +
                     ["| " + " | ".join(str(v) for v in r) + " |" for r in df.itertuples(index=False)])


def coin_moves(coins):
    out = []
    for c in coins:
        d = pd.read_csv(DATA / f"kraken_{c}_1d.csv", usecols=["timestamp", "close"])
        d["day"] = pd.to_datetime(d.timestamp).dt.normalize()
        d = d.sort_values("day")
        nxt = d.day.shift(-1)
        d["move"] = np.where(nxt - d.day == pd.Timedelta(days=1), d.close.shift(-1) / d.close - 1, np.nan)
        out.append(d.assign(coin=c)[["coin", "day", "move"]])
    return pd.concat(out)


def measures(A, label, moves):
    A = A.copy()
    A["box"] = A.regime + " " + A.side
    A["own"] = A.groupby(["s", "box"]).ret.transform("mean")
    A["exc"] = A.ret - A.own
    A["n"] = A.groupby(["coin", "day", "box"]).s.transform("size")
    A["nb"] = A.n.map(bucket)
    G = A.groupby(["coin", "day", "box"]).agg(n=("s", "size"), comb=("ret", "mean"), exc=("exc", "mean")).reset_index()
    G["nb"] = G.n.map(bucket)
    G = G.merge(moves, on=["coin", "day"], how="left")
    out = [f"## {label}: {A.s.nunique()} strategies, {len(A):,} active strategy-coin-days, {len(G):,} box-coin-days\n"]

    # measure 1
    rows = []
    for box in sorted(G.box.unique()) + ["all boxes"]:
        g = G if box == "all boxes" else G[G.box == box]
        a = A if box == "all boxes" else A[A.box == box]
        for _, _, lab in BUCKETS:
            gg, aa = g[g.nb == lab], a[a.nb == lab]
            if gg.empty:
                continue
            rows.append({"box": box, "n": lab, "coin-days": len(gg), "days": gg.day.nunique(),
                         "per strategy %": pct(aa.ret.mean()), "above own mean %": pct(aa.exc.mean()),
                         "± (by day)": pct(se_by_day(aa, "exc")), "combination %": pct(gg.comb.mean()),
                         "± (by day) ": pct(se_by_day(gg, "comb")), "combination > 0": f"{(gg.comb > 0).mean():.0%}"})
    m1 = pd.DataFrame(rows)
    out += ["### 1. n and profit, box by box\n", md(m1), ""]

    # measure 2: agreement on the coin-day (every box of that coin and day)
    cd = A.groupby(["coin", "day", "side"]).s.size().unstack(fill_value=0)
    A2 = A.join(cd, on=["coin", "day"])
    A2["same"] = np.where(A2.side == "long", A2["long"], A2["short"])
    A2["opp"] = np.where(A2.side == "long", A2["short"], A2["long"])
    A2["cls"] = np.select([(A2.same == 1) & (A2.opp == 0), (A2.same >= 2) & (A2.opp == 0)], ["alone", "agreeing"], "disagreeing")
    rows = []
    for side in ("long", "short", "both sides"):
        a = A2 if side == "both sides" else A2[A2.side == side]
        for cls in ("alone", "agreeing", "disagreeing"):
            aa = a[a.cls == cls]
            if aa.empty:
                continue
            rows.append({"side": side, "class": cls, "strategy-coin-days": len(aa), "days": aa.day.nunique(),
                         "per strategy %": pct(aa.ret.mean()), "above own mean %": pct(aa.exc.mean()),
                         "± (by day)": pct(se_by_day(aa, "exc"))})
    a = A2[A2.cls == "agreeing"]
    for _, _, lab in BUCKETS[1:]:
        aa = a[a.same.map(bucket) == lab]
        if len(aa):
            rows.append({"side": "both sides", "class": f"agreeing, {lab} together", "strategy-coin-days": len(aa),
                         "days": aa.day.nunique(), "per strategy %": pct(aa.ret.mean()),
                         "above own mean %": pct(aa.exc.mean()), "± (by day)": pct(se_by_day(aa, "exc"))})
    out += ["### 2. Agreement (all active strategies of the coin-day)\n", md(pd.DataFrame(rows)), ""]

    # measure 3: similarity of the active strategies
    G["sim"] = np.nan
    sim_rows = []
    for box, a in A.groupby("box"):
        P = a.pivot_table(index=["coin", "day"], columns="s", values="ret")
        C = P.corr(min_periods=30)
        multi = a[a.n >= 2].groupby(["coin", "day"]).s.apply(list)
        vals = {}
        for key, ss in multi.items():
            cs = [C.at[i, j] for i, j in itertools.combinations(ss, 2)]
            cs = [c for c in cs if not np.isnan(c)]
            vals[key] = np.mean(cs) if cs else np.nan
        sv = pd.Series(vals, dtype=float)
        if not sv.empty:
            sv.index.names = ["coin", "day"]
        m = (G.box == box) & (G.n >= 2)
        G.loc[m, "sim"] = [sv.get((c, d), np.nan) for c, d in zip(G.loc[m, "coin"], G.loc[m, "day"])]
        tri = C.where(np.triu(np.ones(C.shape, bool), 1)).stack()
        sim_rows.append({"box": box, "pairs with 30+ shared coin-days": len(tri), "their mean correlation": f"{tri.mean():.2f}" if len(tri) else "",
                         "pairs at 0.6+": int((tri >= 0.6).sum())})
    out += ["### 3a. Pairs of strategies sharing coin-days, by box\n", md(pd.DataFrame(sim_rows)), ""]
    A3 = A.merge(G[["coin", "day", "box", "sim"]], on=["coin", "day", "box"])
    rows = []
    for box in sorted(G.box.unique()) + ["all boxes"]:
        a = A3 if box == "all boxes" else A3[A3.box == box]
        for lo, hi, lab in SIM:
            aa = a[(a.sim >= lo) & (a.sim < hi)]
            if len(aa) < 1:
                continue
            rows.append({"box": box, "mean pair correlation": lab, "strategy-coin-days": len(aa), "days": aa.day.nunique(),
                         "mean n": f"{aa.n.mean():.1f}", "per strategy %": pct(aa.ret.mean()),
                         "above own mean %": pct(aa.exc.mean()), "± (by day)": pct(se_by_day(aa, "exc"))})
    out += ["### 3b. n ≥ 2: profit by how similar the active strategies are\n", md(pd.DataFrame(rows)), ""]

    # measure 4: the market
    A4 = A.merge(G[["coin", "day", "box", "move"]], on=["coin", "day", "box"])
    A4["size"] = A4.move.abs()
    G["size"] = G.move.abs()
    rows = []
    for _, _, lab in BUCKETS:
        g = G[G.nb == lab]
        if len(g):
            rows.append({"n": lab, "box-coin-days": len(g), "coin's move size %": pct(g["size"].mean(), 2),
                         "coin's move, long boxes %": pct(g[g.box.str.endswith("long")].move.mean(), 3),
                         "coin's move, short boxes %": pct(g[g.box.str.endswith("short")].move.mean(), 3),
                         "share of strong days (top third of its box)": ""})
    G["third"] = G.groupby("box")["size"].transform(lambda x: pd.qcut(x.rank(method="first"), 3, labels=["quiet", "middle", "strong"]))
    m4 = pd.DataFrame(rows)
    for i, (_, _, lab) in enumerate([b for b in BUCKETS if (G.nb == b[2]).any()]):
        g = G[G.nb == lab]
        m4.loc[i, "share of strong days (top third of its box)"] = f"{(g.third == 'strong').mean():.0%}"
    A4 = A4.merge(G[["coin", "day", "box", "third"]], on=["coin", "day", "box"])
    rows = []
    for third in ("quiet", "middle", "strong"):
        a = A4[A4.third == third]
        for _, _, lab in BUCKETS:
            aa = a[a.nb == lab]
            if len(aa):
                rows.append({"coin's move": third, "n": lab, "strategy-coin-days": len(aa), "per strategy %": pct(aa.ret.mean()),
                             "above own mean %": pct(aa.exc.mean()), "± (by day)": pct(se_by_day(aa, "exc"))})
    out += ["### 4a. n against the coin's own move (close to next close: the day the positions earn)\n", md(m4), "",
            "### 4b. Above own mean, by n, within thirds of the coin's move size (all boxes)\n", md(pd.DataFrame(rows)), ""]
    return "\n".join(out), m1


def main():
    A = pd.read_csv(HERE / "active.csv.gz", parse_dates=["day"])
    C = pd.read_csv(HERE / "candidates.csv")
    moves = coin_moves(sorted(A.coin.unique()))
    head = ["# Combination picture, crowding: the tables (made by analyse.py; read in runs/COMBINATION_PICTURE_CROWDING_RUN.md)", "",
            f"Candidates: {len(C)} (v7's `candidates`); confirmed and paying on their common record: {int(C.confirmed_paying.sum())}; "
            f"in v7: {int(C.in_v7.sum())} (of which confirmed and paying: {int((C.in_v7 & C.confirmed_paying).sum())}). "
            "Returns in % per coin-day. ± : one standard error by day.", ""]
    parts = []
    for label, keep in (("All 122 candidates", C.s), ("Confirmed and paying candidates", C.s[C.confirmed_paying]), ("v7's 19 strategies", C.s[C.in_v7])):
        txt, m1 = measures(A[A.s.isin(set(keep))], label, moves)
        parts.append(txt)
        m1.to_csv(HERE / f"m1_{label.split()[0].lower()}.csv", index=False)
    (HERE / "results.md").write_text("\n".join(head + parts) + "\n")
    print("written", HERE / "results.md")


if __name__ == "__main__":
    main()
