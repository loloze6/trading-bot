"""Regime or strategy (picture, 2026-12-01), second reading: (a) Q1, the direction's need read by days against the
money by box and side; (b) Q2 with each bucket's noise; (c) candidate 5, the label's own truth (what a coin does after
each label; false changes; periods ending soon); (d) how the candidates agree, coin-day by coin-day, and how stable
their split is between the two halves of the windows. Reads diagnose.py's out/c_*.pkl and coin_day_truth.csv.gz.

Why this cannot leak: finished records and later prices read after the fact, on purpose, to judge labels; nothing here
feeds a decision.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import diagnose as D

OUT = D.OUT
TREND = ("rising", "choppy", "falling")


def se_net(g):
    d = g.groupby("day").contribution.sum()
    return 100 * d.std() * np.sqrt(len(d)) if len(d) > 1 else np.nan


def q1(name, c, hcd, per, direction_table):
    fallw = per[per.holding_return < D.FALL].window.tolist(); weak = per[per.weak].window.tolist()
    out = [f"\n## {name}\n"]
    out.append("\nThe rule's table (need = the market's share of the regime on the weak windows; supply = strategies "
               "naming the regime exactly, on the side; score = need / (1 + supply)), top 6:\n\n")
    out.append(D.md(pd.DataFrame(direction_table)[["regime", "side", "share", "named_exactly", "score"]].head(6)))
    for lab, wins in (("weak windows", weak), ("falling-market windows", fallw)):
        h = hcd[hcd.w.isin(wins) & hcd.regime.notna()].copy()
        h["pts"] = 100 * h.hold / h.n
        opp = h.groupby("regime").pts.sum()
        share = h.groupby("regime").size() / len(hcd[hcd.w.isin(wins)])
        rows = []
        cc = c[c.w.isin(wins) & (c.side != "")]
        for p in opp.index:
            for s in ("long", "short"):
                o = opp[p] * (1 if s == "long" else -1)
                g = cc[(cc.regime == p) & (cc.side == s)]
                # the box's money on days the label was right / wrong (the rule's own verdict 19 days later)
                hh = h[h.regime == p].merge(D.TRUTH[["coin", "D", "hindsight_trend_confirmed"]], left_on=["coin", "Dprev"], right_on=["coin", "D"], how="left")
                ok = hh.hindsight_trend_confirmed == p.split(" ")[0]
                sign = 1 if s == "long" else -1
                rows.append({"box": f"{p} {s}", "need by days (share)": share[p], "money there (a full position, points)": o,
                             "of it, label right": sign * hh[ok].pts.sum(), "of it, label wrong": sign * hh[~ok].pts.sum(),
                             "the portfolio took": 100 * g.contribution.sum(), "its coin-days": len(g)})
        t = pd.DataFrame(rows).sort_values("money there (a full position, points)", ascending=False)
        out.append(f"\n### {lab}: the money by box and side, beside the need by days\n\n")
        out.append(D.md(t, pct_cols=("need by days (share)",)))
    return "".join(out)


def q2_noise(name, c, per):
    fallw = per[per.holding_return < D.FALL].window.tolist()
    s = c[(c.side == "long") & c.w.isin(fallw) & c.trend.isin(["rising", "choppy"])]
    rows = []
    for lo, hi in ((0, 20), (0, 40), (41, 1e9)):
        g = s[(s.days_to_falling.fillna(1e8) >= lo) & (s.days_to_falling.fillna(1e8) <= hi)]
        rows.append({"days until falling": f"{lo}-{'' if hi > 1e8 else int(hi)}", "coin-days": len(g),
                     "share of coin-days": len(g) / len(s), "net": f"{100 * g.contribution.sum():+.2f} ± {se_net(g):.2f}",
                     "per 1,000 coin-days": 1000 * 100 * g.contribution.sum() / max(1, len(g))})
    return f"\n## {name}: longs labelled rising or choppy in falling-market windows ({len(s)} coin-days, net {100 * s.contribution.sum():+.2f})\n\n" + D.md(pd.DataFrame(rows), pct_cols=("share of coin-days",))


def label_truth(t):
    """Candidate 5: what a coin does after each label (25 coins, every day of the research span), and the changes."""
    out = ["\n## After each label: the coin's mean return over the next 5, 20, 60 days, and how often it is up\n\n"]
    rows = []
    for col, states in (("known_trend", TREND), ("known_agitation", ("calm", "agitated"))):
        for st in states:
            g = t[t[col] == st]
            r = {"label": st, "coin-days": len(g)}
            for h in (5, 20, 60):
                x = g[f"hindsight_fwd_{h}"].dropna()
                r[f"mean {h} d"] = f"{100 * x.mean():+.1f} %"; r[f"up {h} d"] = f"{100 * (x > 0).mean():.0f} %"
            rows.append(r)
    allx = {h: t[f"hindsight_fwd_{h}"].dropna() for h in (5, 20, 60)}
    rows.append({"label": "every day", "coin-days": len(t), **{k: v for h in (5, 20, 60) for k, v in
                 ((f"mean {h} d", f"{100 * allx[h].mean():+.1f} %"), (f"up {h} d", f"{100 * (allx[h] > 0).mean():.0f} %"))}})
    out.append(D.md(pd.DataFrame(rows)))
    # changes of the trend label: false changes (back within 20 days), periods ending within 20 days of starting
    ch = []
    for coin, g in t.sort_values("day").groupby("coin"):
        v = g.known_trend.to_numpy()
        runs = []
        start = 0
        for i in range(1, len(v) + 1):
            if i == len(v) or v[i] != v[start]:
                runs.append((v[start], i - start, start, i == len(v))); start = i
        for k, (st, n, s0, last) in enumerate(runs):
            if st == "unknown" or last or k == 0:
                continue
            ch.append({"state": st, "length": n, "back": k + 1 < len(runs) and runs[k + 1][0] == runs[k - 1][0] and n <= D.K})
    ch = pd.DataFrame(ch)
    rows = []
    for st in TREND:
        g = ch[ch.state == st]
        rows.append({"label": st, "completed periods": len(g), "median length (days)": int(g.length.median()),
                     "ended within 20 days": f"{100 * (g.length <= D.K).mean():.0f} %",
                     "ended within 20 days and went back": f"{100 * g.back.mean():.0f} %"})
    out.append("\n## The trend label's periods (25 coins, research span; first and last period of each coin left out)\n\n")
    out.append(D.md(pd.DataFrame(rows)))
    return "".join(out)


def agreement(c):
    ms = ["v_confirmed", "v_centred", "v_move", "v_edge", "v_edge_before", "v_fast", "v_slow", "v_market", "v_btc"]
    x = c[(c.side != "")].drop_duplicates(["coin", "D"])
    rows = []
    for a in ms:
        r = {"measure": D.MEASURES[a].split(" (")[0]}
        for b in ms:
            k = (x[a] != "undetermined") & (x[b] != "undetermined")
            r[b.replace("v_", "")] = f"{100 * (x[a][k] == x[b][k]).mean():.0f}"
        rows.append(r)
    return "\n## Agreement of the verdicts, coin-day by coin-day (share of the portfolio's coin-days where two measures give the same verdict, %)\n\n" + D.md(pd.DataFrame(rows))


def stability(name, c):
    rows = []
    s = c[c.side != ""]
    for m in D.MEASURES:
        r = {"measure": D.MEASURES[m].split(" (")[0]}
        for half, ws in (("w1-w16", range(1, 17)), ("w17-w32", range(17, 33))):
            g = s[s.w.isin(ws)]
            wr, rt = g[g[m] == "wrong"], g[g[m] == "right"]
            r[f"{half}: wrong share"] = f"{100 * len(wr) / max(1, len(wr) + len(rt)):.0f} %"
            r[f"{half}: per 1,000, wrong / right"] = f"{1e5 * wr.contribution.sum() / max(1, len(wr)):+.2f} / {1e5 * rt.contribution.sum() / max(1, len(rt)):+.2f}"
        rows.append(r)
    return f"\n## {name}: every boxed position, the two halves of the windows\n\n" + D.md(pd.DataFrame(rows))


def one_gen_table(weak):
    """The direction's table for the one-generation portfolio, by the rule (analyse_portfolio's own functions): the
    need on its 122 candidates (the 97 naming no market and the 25 replayed), on its weak windows; the supply as today."""
    A = D.A
    v6p = json.loads((D.STEPS / "orchestration/combine/portfolios/v6/portfolio.json").read_text())
    keys = [k for k in v6p["candidates"] if k not in D.OLD_STATE]
    keys += sorted(f"{f.parent.name}__{f.stem}" for f in (D.STEPS / "orchestration/common_record").glob("replay_*/*.json"))
    rows = D.rows_for(keys)
    shares, read = A.market_shares(keys, rows, weak)
    strategies = A.TB.map_strategies(D.STEPS)
    c = A.TB.choose(strategies=strategies, shares=shares)
    return c["table"], read


def main():
    t = pd.read_csv(OUT / "coin_day_truth.csv.gz", parse_dates=["day"])
    D.TRUTH = t.rename(columns={"day": "D"})
    v6 = {b["key"]: b["weight"] for b in json.loads((D.STEPS / "orchestration/combine/portfolios/v6/portfolio.json").read_text())["books"]}
    og = json.loads(D.ONE_GEN.read_text())[D.ONE_GEN_ENTRY]
    v6dir = json.loads((D.STEPS / "orchestration/portfolio_analysis/v6/direction.json").read_text())
    parts = {"q1": ["# Q1, second reading: the need by days against the money by box and side (extra.py)\n"],
             "q2": ["# Q2, with the noise (one standard error, by day) (extra.py)\n"], "agree": ["# The candidates: agreement and stability (extra.py)\n"]}
    for name, w, tab, pk in (("v6", v6, v6dir["table"], "c_v6.pkl"),
                             ("one generation (no rule 3, shared days 0.6)", og["books"], None, "c_one_gen.pkl")):
        c = pd.read_pickle(OUT / pk)
        _, per, hcd = D.portfolio(w)
        hcd["Dprev"] = pd.to_datetime(hcd.day) - pd.Timedelta(days=1)
        if tab is None:
            tab, read = one_gen_table(per[per.weak].window.tolist())
            parts["q1"].append(f"\n(one generation: the need read on {read} candidates' common records)\n")
        parts["q1"].append(q1(name, c, hcd, per, tab))
        parts["q2"].append(q2_noise(name, c, per))
        parts["agree"].append(stability(name, c))
        if name == "v6":
            parts["agree"].append(agreement(c))
    (OUT / "q1_need_vs_money.md").write_text("".join(parts["q1"]))
    (OUT / "q2_noise.md").write_text("".join(parts["q2"]))
    (OUT / "candidates_agreement.md").write_text("".join(parts["agree"]))
    (OUT / "label_truth.md").write_text("# Candidate 5: the label's own truth, independent of any strategy (extra.py)\n" + label_truth(t))
    print("written")


if __name__ == "__main__":
    main()
