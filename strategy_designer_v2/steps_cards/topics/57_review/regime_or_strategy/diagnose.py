"""Regime or strategy (picture, 2026-12-01): the portfolios' and three strategies' contributions split by each candidate
measure of "was the coin really in the regime its label says", plus Q1 (the direction against the money) and Q2 (the
long losses by distance to the coin's next regime change). Reads finished records only; writes out/*.md and *.csv.

Why this cannot leak: it reads finished records and the coin-day table (coin_day_truth.py) after the fact; its
`hindsight_` columns use later prices ON PURPOSE, to judge a label, and nothing here feeds a decision.

  VENV_PYTHON diagnose.py        (the pinned venv: trading-bot/requirements.txt)
"""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
for p in ("common", "orchestration/combine/helper", "orchestration/portfolio_analysis/helper"):
    sys.path.insert(0, str(STEPS / p))
import analyse_portfolio as A  # noqa: E402
import combine as cb  # noqa: E402
import update as up  # noqa: E402
import coin_day_truth as T  # noqa: E402

OUT = HERE / "out"; OUT.mkdir(exist_ok=True)
FALL, RISE = -0.10, 0.10            # a falling- / rising-market window: holding loses / gains more than 10 %
K = T.HOLD                          # 20 days: the rule's own confirmation length
ONE_GEN = STEPS / "runs" / "portfolio_rules_quick" / "one_generation.json"
ONE_GEN_ENTRY = "no rule 3, shared days 0.6"
OLD_STATE = {o["key"].replace("/", "__") for o in json.loads((STEPS / "topics/57_review/regime_retest/order.json").read_text())}
SINGLE = {
    "rising book (replay, night7_panic 038-02)": "replay_night7_panic_run__038-02_rising-market-range-scaled-continuation_1d",
    "falling book failed on 25 coins (replay, night9_fallcalmfade 070-01.b1.b1)": "replay_night9_fallcalmfade_run__070-01.b1.b1_calm-decline-depth-fade_1d",
}


def rows_for(keys):
    books = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    out = {}
    for k in keys:
        run, rid = k.split("__", 1)
        out[k] = books.get(k, {"key": k, "run": run, "id": rid})
    return out


def portfolio(weights):
    """The analysis's contributions and windows for any weights (analyse_portfolio's own functions)."""
    rows = rows_for(weights)
    c = A.contributions(weights, rows)
    port_cd, _ = cb.per_coin(weights, rows, up.COMMON)
    port = port_cd.groupby(level="day").mean().dropna()
    hold = up.holding(weights, rows)
    wday = c.groupby("day").w.first()
    daily = pd.DataFrame({"day": port.index, "ret": port.to_numpy(), "w": wday.reindex(port.index).to_numpy()})
    per = pd.DataFrame(A.periods(daily, hold, A.rule_bars()))
    hcd = up.holding_coin_days(weights, rows).rename("hold").reset_index()
    n = c.groupby("day").coin.nunique()
    hcd["n"] = hcd.day.map(n)
    at = c.drop_duplicates(["coin", "day"]).set_index(["coin", "day"]).regime
    hcd["regime"] = at.reindex(pd.MultiIndex.from_arrays([hcd.coin, hcd.day])).to_numpy()
    hcd["w"] = hcd.day.map(wday)
    return c, per, hcd


def label(c, truth):
    """Each contribution row with its side, its label's trend, and each candidate's verdict on the label."""
    c = c.copy()
    c["side"] = np.where(c.group.str.endswith(" long"), "long", np.where(c.group.str.endswith(" short"), "short", ""))
    c["trend"] = c.regime.str.split(" ").str[0]
    c["D"] = pd.to_datetime(c.day) - pd.Timedelta(days=1)
    t = truth.rename(columns={"day": "D"})
    c = c.merge(t, on=["coin", "D"], how="left")
    lab = c.trend
    def verdict(ok, known):
        return np.where(~known | lab.isna(), "undetermined", np.where(ok, "right", "wrong"))
    hf = c.hindsight_trend_confirmed
    c["v_confirmed"] = verdict(hf == lab, hf.notna())
    hc = c.hindsight_trend_centred
    c["v_centred"] = verdict(hc == lab, hc.notna())
    mv, sw = c.hindsight_move_20d, c.hindsight_move_20d.abs()   # sign of the move; choppy: within one expected swing
    tm = c.hindsight_trend_move
    ok_move = np.where(lab == "rising", mv > 0, np.where(lab == "falling", mv < 0, tm == "choppy"))
    c["v_move"] = verdict(ok_move, mv.notna() & tm.notna())
    to = c.days_to_change.fillna(1e9); since = c.days_since_change.fillna(1e9)
    c["v_edge"] = verdict((to > K) & (since > K), pd.Series(True, index=c.index))
    c["v_edge_before"] = verdict(to > K, pd.Series(True, index=c.index))          # only the lag: K days before a change
    c["v_fast"] = verdict(c.known_trend_fast == lab, c.known_trend_fast.isin(["rising", "falling", "choppy"]))
    c["v_slow"] = verdict(c.known_trend_slow == lab, c.known_trend_slow.isin(["rising", "falling", "choppy"]))
    c["v_market"] = verdict(c.known_market_trend == lab, c.known_market_trend.isin(["rising", "falling", "choppy"]))
    c["v_btc"] = verdict(c.known_btc_trend == lab, c.known_btc_trend.isin(["rising", "falling", "choppy"]))
    return c


MEASURES = {"v_confirmed": "0. the rule's own verdict 19 days later (closes D..D+19)",
            "v_centred": "1. hindsight, the rule on a centred window",
            "v_move": "1b. hindsight, the move of the next 20 days",
            "v_edge": "2. distance to a change (20 days each side)",
            "v_edge_before": "2b. the 20 days before a change only",
            "v_fast": "3. a faster rule (100-day mean, 10 days)",
            "v_slow": "3b. a slower rule (200-day mean, 40 days)",
            "v_market": "4. the market's label (25-coin basket)",
            "v_btc": "4b. BTC's label"}


def split(s, m):
    """The 2x2 (label right / wrong / undetermined x earns / loses): points earned, points lost, net, coin-days."""
    out = []
    for v in ("right", "wrong", "undetermined"):
        g = s[s[m] == v]
        out.append({"verdict": v, "earned": 100 * g.contribution.clip(lower=0).sum(), "lost": 100 * g.contribution.clip(upper=0).sum(),
                    "net": 100 * g.contribution.sum(), "coin_days": len(g),
                    "days_earning": int((g.contribution > 0).sum()), "days_losing": int((g.contribution < 0).sum())})
    return out


def se(g):
    """One standard error of a net, by day (the contributions of one day summed: days are the independent unit)."""
    d = g.groupby("day").contribution.sum()
    return 100 * d.std() * np.sqrt(len(d)) if len(d) > 1 else np.nan


def summary_row(s, m):
    sp = {r["verdict"]: r for r in split(s, m)}
    w_, r_ = s[s[m] == "wrong"], s[s[m] == "right"]
    out = {"measure": MEASURES[m],
           "wrong share of coin-days": sp["wrong"]["coin_days"] / max(1, sp["wrong"]["coin_days"] + sp["right"]["coin_days"]),
           "net, label wrong (regime)": f"{sp['wrong']['net']:+.2f} ± {se(w_):.2f}",
           "net, label right (strategy)": f"{sp['right']['net']:+.2f} ± {se(r_):.2f}",
           "per 1,000 coin-days, wrong / right": f"{1000 * sp['wrong']['net'] / max(1, sp['wrong']['coin_days']):+.2f} / {1000 * sp['right']['net'] / max(1, sp['right']['coin_days']):+.2f}",
           "gross loss on wrong-label days": sp["wrong"]["lost"] / (sp["wrong"]["lost"] + sp["right"]["lost"]) if (sp["wrong"]["lost"] + sp["right"]["lost"]) else np.nan,
           "undetermined: coin-days, net": f"{sp['undetermined']['coin_days']}, {sp['undetermined']['net']:+.2f}"}
    return out


def fmt(x):
    if isinstance(x, float):
        return "" if np.isnan(x) else f"{x:+.2f}"
    return str(x)


def md(df, pct_cols=()):
    df = df.copy()
    for col in pct_cols:
        if col in df:
            df[col] = df[col].map(lambda v: "" if pd.isna(v) else f"{100 * v:.0f} %")
    head = "| " + " | ".join(map(str, df.columns)) + " |\n|" + "---|" * len(df.columns) + "\n"
    return head + "\n".join("| " + " | ".join(fmt(v) for v in r) + " |" for r in df.itertuples(index=False)) + "\n"


def by_group(c, mask):
    g = c[mask].groupby("group").agg(points=("contribution", lambda x: 100 * x.sum()), coin_days=("contribution", "size"))
    return g


def opportunity(hcd, windows):
    """Holding's money by label at the previous close on the portfolio's coin-days in these windows: what a full long
    (or short) position on every such coin-day would have made, in points of the portfolio (hold / N_d), and the mean
    daily return."""
    h = hcd[hcd.w.isin(windows)].copy()
    h["pts"] = 100 * h.hold / h.n
    g = h.groupby(h.regime.fillna("unknown")).agg(coin_days=("hold", "size"), mean_daily=("hold", "mean"), long_points=("pts", "sum"))
    g["short_points"] = -g.long_points
    g["mean_daily"] = 100 * g.mean_daily
    g = g.rename(columns={"mean_daily": "mean daily return, %"})
    g["share_of_days"] = g.coin_days / g.coin_days.sum()
    return g


def main():
    truth = pd.read_csv(OUT / "coin_day_truth.csv.gz", parse_dates=["day"])
    v6 = {b["key"]: b["weight"] for b in json.loads((STEPS / "orchestration/combine/portfolios/v6/portfolio.json").read_text())["books"]}
    og_entry = json.loads(ONE_GEN.read_text())[ONE_GEN_ENTRY]
    sets = {"v6": v6, "one generation (no rule 3, shared days 0.6)": og_entry["books"]}
    rep, Q1, Q2, CSV = [], [], [], []
    windows = {}
    for name, w in sets.items():
        c, per, hcd = portfolio(w)
        c = label(c, truth)
        c["old_state"] = c.key.isin(OLD_STATE)
        fallw = per[per.holding_return < FALL].window.tolist(); risew = per[per.holding_return > RISE].window.tolist()
        weak = per[per.weak].window.tolist()
        windows[name] = (fallw, risew, weak)
        boxed = c.side != ""
        old = sorted(set(c[c.old_state].key))
        rep.append(f"\n## {name}\n\nBooks {len(w)}, of them old-state (filtered by the old changing state) {len(old)}. "
                   f"Falling-market windows ({len(fallw)}): {', '.join('w%d' % x for x in fallw)}. Rising ({len(risew)}). "
                   f"Weak ({len(weak)}): {', '.join('w%d' % x for x in weak)}; of them in falling-market windows: "
                   f"{len(set(weak) & set(fallw))}.\n")
        agree = (c.trend == c.known_trend)[boxed & c.known_trend.notna()].mean()
        rep.append(f"Record's label vs the daily rule's label on the same coin-day (boxed rows): {100 * agree:.1f} % equal "
                   "(the difference: hourly and four-hour books read their label at their own bar size).\n")
        subsets = {"(i) longs in falling-market windows": boxed & (c.side == "long") & c.w.isin(fallw),
                   "(i') longs labelled rising or choppy in falling-market windows": boxed & (c.side == "long") & c.w.isin(fallw) & c.trend.isin(["rising", "choppy"]),
                   "(ii) every boxed position in the weak windows": boxed & c.w.isin(weak),
                   "(ii') every boxed position in falling-market windows": boxed & c.w.isin(fallw),
                   "(iv) every boxed position, all windows": boxed}
        if old:
            subsets["(i) longs in falling-market windows, old-state books left out"] = boxed & (c.side == "long") & c.w.isin(fallw) & ~c.old_state
        for sname, mask in subsets.items():
            s = c[mask]
            rep.append(f"\n### {sname}: {len(s)} book-coin-days, net {100 * s.contribution.sum():+.2f} points, "
                       f"lost {100 * s.contribution.clip(upper=0).sum():+.2f}, earned {100 * s.contribution.clip(lower=0).sum():+.2f}\n\n")
            tab = pd.DataFrame([summary_row(s, m) for m in MEASURES])
            rep.append(md(tab, pct_cols=("wrong share of coin-days", "gross loss on wrong-label days")))
            for m in MEASURES:
                for r in split(s, m):
                    CSV.append({"set": name, "subset": sname, "measure": m, **r})
        # Q1: the money by box and side
        g_weak, g_fall, g_rise = by_group(c, c.w.isin(weak)), by_group(c, c.w.isin(fallw)), by_group(c, c.w.isin(risew))
        q = pd.concat({"weak windows": g_weak, "falling-market windows": g_fall, "rising-market windows": g_rise}, axis=1).fillna(0)
        q.columns = [f"{a}, {b}" for a, b in q.columns]
        q = q.sort_values("falling-market windows, points")
        Q1.append(f"\n## {name}: points and book-coin-days by box\n\n" + md(q.reset_index()))
        for lab_, wins in (("weak windows", weak), ("falling-market windows", fallw)):
            o = opportunity(hcd, wins).sort_values("long_points")
            Q1.append(f"\n### {name}: holding's money by the coin's label at the previous close, {lab_} "
                      "(a full long / short on every portfolio coin-day; points of the portfolio)\n\n" +
                      md(o.reset_index().rename(columns={"regime": "label"}), pct_cols=("share_of_days",)))
        # Q2: the long losses by distance to the next entry into falling and to the next change
        s = c[boxed & (c.side == "long") & c.w.isin(fallw) & c.trend.isin(["rising", "choppy"])].copy()
        bins = [-1, K, 2 * K, 3 * K, 120, 1e9]
        names = ["0-20", "21-40", "41-60", "61-120", "over 120"]
        for col, title in (("days_to_falling", "days until the coin's label next becomes falling"),
                           ("days_to_change", "days until the coin's label next changes (any change)"),
                           ("days_since_change", "days since the coin's label last changed")):
            b = pd.cut(s[col].fillna(1e8), bins, labels=names)
            t = s.groupby(b, observed=False).agg(coin_days=("contribution", "size"), net=("contribution", lambda x: 100 * x.sum()),
                                                 lost=("contribution", lambda x: 100 * x.clip(upper=0).sum()),
                                                 earned=("contribution", lambda x: 100 * x.clip(lower=0).sum()))
            t["share of coin-days"] = t.coin_days / t.coin_days.sum()
            t["share of net loss"] = t.net / t.net.sum() if t.net.sum() < 0 else np.nan
            t["share of losses"] = t.lost / t.lost.sum()
            Q2.append(f"\n## {name}: longs labelled rising or choppy in falling-market windows, by {title}\n\n"
                      f"{len(s)} book-coin-days; net {100 * s.contribution.sum():+.2f} points.\n\n" +
                      md(t.reset_index().rename(columns={col: "distance"}), pct_cols=("share of coin-days", "share of net loss", "share of losses")))
        for tr in ("rising", "choppy"):
            st = s[s.trend == tr]
            b = pd.cut(st.days_to_falling.fillna(1e8), bins, labels=names)
            t = st.groupby(b, observed=False).agg(coin_days=("contribution", "size"), net=("contribution", lambda x: 100 * x.sum()))
            Q2.append(f"\n### {name}: label {tr} only, by days until falling\n\n" + md(t.reset_index().rename(columns={"days_to_falling": "distance"})))
        c.to_pickle(OUT / f"c_{'v6' if name == 'v6' else 'one_gen'}.pkl")
    # (iii) three single strategies, each as a portfolio of one at weight 1 (its own coin-days)
    fallw = windows["v6"][0]
    single = dict(SINGLE)
    single["naming no market, long and short, in v6 and the one generation (paying_rerun 001-01)"] = next(k for k in v6 if k.startswith("paying_rerun_run__001-01"))
    single["naming no market, in practice short in falling markets, v6's largest weight (night9_fallcalmfade 074-01.b1.d2)"] = next(k for k in v6 if k.startswith("night9_fallcalmfade_run__074-01"))
    for title, k in single.items():
        c, per, hcd = portfolio({k: 1.0})
        c = label(c, truth)
        boxed = c.side != ""
        rep.append(f"\n## (iii) {title}\n\n")
        for sname, mask in (("all windows", boxed), ("falling-market windows (v6's)", boxed & c.w.isin(fallw))):
            s = c[mask]
            rep.append(f"\n### {sname}: {len(s)} coin-days, net {100 * s.contribution.sum():+.2f} points (mean over its coins), "
                       f"lost {100 * s.contribution.clip(upper=0).sum():+.2f}\n\n")
            rep.append(md(pd.DataFrame([summary_row(s, m) for m in MEASURES]), pct_cols=("wrong share of coin-days", "gross loss on wrong-label days")))
            for m in MEASURES:
                for r in split(s, m):
                    CSV.append({"set": title, "subset": sname, "measure": m, **r})
        sides = c[boxed].groupby(["side", "trend"]).contribution.agg(["size", lambda x: 100 * x.sum()])
        rep.append("\nIts coin-days by side and label trend (count, points): " + "; ".join(f"{a} {b}: {int(r.iloc[0])}, {r.iloc[1]:+.2f}" for (a, b), r in sides.iterrows()) + "\n")
    (OUT / "split.md").write_text("# The candidates' splits (diagnose.py)\n" + "".join(rep))
    (OUT / "q1_money_by_box.md").write_text("# Q1: where the money is lost and could be earned (diagnose.py)\n" + "".join(Q1))
    (OUT / "q2_turn.md").write_text("# Q2: the long losses by distance to the coin's regime change (diagnose.py)\n" + "".join(Q2))
    pd.DataFrame(CSV).to_csv(OUT / "split.csv", index=False)
    print("written", [p.name for p in OUT.iterdir()])


if __name__ == "__main__":
    main()
