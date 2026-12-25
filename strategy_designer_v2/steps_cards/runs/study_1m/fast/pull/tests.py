"""Dig 18, pull: tests 2 and 3 of v28 (common/path_to_live.md) again on whole records, by their own code. Written before any figure.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore pull/tests.py t2 | days | t3   -> pull/tables/test2_whole.json, test3_whole.json
t2: final_test.portfolio_checks on v28's strategies and weights, common records + filled windows (whole.py's way in). The committed side must give Sharpe 2.461 and +1.397 over holding first. Not remade: the bot's loading of the strategies (reads no record); the trades of filled windows are not counted (trades a day is then a floor).
days: test 3's days, put together from what exists, no new backtest: 2016 to 2021 the 19 shared coins from the whole spot records (the joined series is spot's until 2022-03-24 at the earliest: checked on the 24 coins' hours), the 5 others from the events session (its later/five/tables/days.csv.gz, commit a70fe9fb46b); from 2022 later/two/tables/by_strategy_bot.csv.gz of the study branch (joined prices; it leaves out rows of zeros: put back on every day of a window test3_count.py says runs, its first day apart, as book_days does).
t3: path_to_live.choice's own steps (at_same_risk, lead, choice_answer, measured costs) on those days, both versions. FIRST CHECK: beside the committed answer: v28 +63.6 % a year (2.617), v8 +48.7 % (2.14), lead 9.5 %, luck 3.2 %, from 2022 7.1 %. If the records had no hole, the figures must be the same or nearly.
 Beside, decides nothing: the same reading on the days from 2022 only, each version sized again on those days.
Nothing is written in portfolios/; no live file: the version's file is made in a scratch folder by the bot's tool, as test 3 does.
EXPECTED: test 2 stays CANDIDATE; test 3 the same answer within a point a year.   Why this can't leak: finished days of the research years; strategies and weights unchanged."""
import os, sys, json; what = sys.argv[1]; from pathlib import Path; H = Path(__file__).resolve().parent; T = H / "tables"; O = Path("/root/pull")
if what in ("t2", "days"): sys.argv = ["whole.py", "x"]; sys.path.insert(0, str(H)); import whole as w
else: os.environ["PRICE_SERIES"] = "joined"
import numpy as np, pandas as pd
def t2():
    import final_test as ft
    W = {b["key"]: b["weight"] for b in json.loads((w.V / "portfolio.json").read_text())["books"]}; o = {}
    for n in ("committed", "whole"):
        if n == "whole": assert "\nEND" in (O / "fill_all.log").read_text(); w.patch()
        c = ft.portfolio_checks(W, w.jr.ROWS, "common"); o[n] = {"answer": "CANDIDATE" if c["all_passed"] else "NOT A CANDIDATE", "measures": {x["measure"]: round(float(x["value"]), 3) for x in c["checks"]}, "passed": {x["measure"]: bool(x["passed"]) for x in c["checks"]}, **{k: c["informative"][k] for k in ("yearly", "worst_fall", "holding_sharpe", "at_worst_fall_20pct", "days", "coin_days")}}
        print(n, json.dumps(o[n], default=str), flush=True)
    (T / "test2_whole.json").write_text(json.dumps(o, indent=1, default=str) + "\n")
def days():
    assert "\nEND" in (O / "fill_all.log").read_text()
    V = w.V.parent; ks = sorted({b["key"] for v in ("v8", "v28") for b in json.loads((V / v / "portfolio.json").read_text())["books"]}); N = {w.jo.name(k): k for k in ks}; live = [c[:-3] for c in json.loads((V / "v28/path_to_live.json").read_text())["2"]["live_coins"]]; C = set(w.cn.common_record_coins()); old = [c for c in live if c in C]; five = [c for c in live if c not in C]; assert len(old) == 19; A = []
    for n, k in N.items():
        d = w.bt.book_days(w.up.record_dir(w.jr.ROWS[k]), old).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]]; m = w.missing(k); d = (d if m is None else pd.concat([d, m])).reset_index(); d["coin"] = d.coin.str[:-3]; A.append(d[d.coin.isin(old) & (d.day < "2022-01-01")].assign(strategy=n))
    a = pd.concat(A); e = pd.read_csv(O / "five/days.csv.gz", parse_dates=["day"]); assert set(e.strategy) <= set(N) and set(e.coin) <= set(five) and e.day.max() < pd.Timestamp("2022-01-01"); e = e.dropna(subset=["ret"]); e = e[e.day.map(w.WI).ne((e.day - pd.Timedelta(days=1)).map(w.WI)).eq(False)]
    b = pd.read_csv(O / "by_strategy_bot.csv.gz", parse_dates=["day"]); b["coin"] = b.coin.replace({"1000SHIB": "SHIB"}); r = pd.read_csv(O / "test3_runs.csv.gz"); r = r[(r.window >= 19) & (r.answer == "run")]; G = []
    for i, x in r.groupby("window"): dd = pd.date_range(w.W[i - 1]["test"]["start"], w.W[i - 1]["test"]["end"])[1:]; G.append(x[["strategy", "coin"]].merge(pd.DataFrame({"day": dd}), how="cross"))
    g = pd.concat(G); g["strategy"] = g.strategy.map(w.jo.name); j = g.merge(b, on=["strategy", "coin", "day"], how="outer", indicator=True); print("from 2022: grid", len(g), "rows with something", len(b), "of them outside the grid", int((j._merge == "right_only").sum())); c = j.drop(columns="_merge").fillna({"ret": 0, "prev_pos": 0, "turn": 0})
    x = pd.concat([a, e, c])[["strategy", "coin", "day", "ret", "prev_pos", "turn"]]; assert not x.duplicated(["strategy", "coin", "day"]).any(); assert x.day.max() <= pd.Timestamp("2026-08-31"); z = x.assign(window=x.day.map(w.WI)); have = set(zip(z.strategy, z.coin, z.window)); R = pd.read_csv(O / "test3_runs.csv.gz"); want = {(w.jo.name(k), c, i) for k, c, i in R[R.answer == "run"][["strategy", "coin", "window"]].itertuples(index=False)}; no, more = want - have, have - want; o = {"coin-windows the engine's rule runs": len(want), "with rows": len(want & have), "without rows": sorted(no), "rows the rule does not ask for": len(more), "of them to 2021": sum(i <= 18 for _, _, i in more)}; (T / "test3_complete.json").write_text(json.dumps(o, indent=1) + "\n"); print({k: v if not isinstance(v, list) else (len(v), v[:8]) for k, v in o.items()}); assert len(no) <= 4, "holes"      # 4: the engine stopped, XLM w8 (events session)
    x["book"] = x.strategy.map(N); x["coin"] += "USD"; x.to_pickle(O / "t3_days.pkl"); print(len(x), "rows", x.groupby(x.day.dt.year).size().to_dict(), "coins", x.coin.nunique(), "strategies", x.book.nunique())
def t3():
    S = H.parents[3]; sys.path[:0] = [str(S / p) for p in ("orchestration/path_to_live/helper", "common")]; import path_to_live as pl, portfolio_book as pb, backtest as bt, tempfile
    D = pd.read_pickle(O / "t3_days.pkl"); live = json.loads((pl.up.PORTFOLIOS / "v28/path_to_live.json").read_text()); coins = live["2"]["live_coins"]; L = json.loads(pb.LIVE.read_text()); assert sorted(L["coins"]) == sorted(coins); out = {"committed": {k: live["3"][k] for k in ("answer", "lead", "luck", "lead_from_2022")}}
    for n, s in (("whole, 2016 to 2026 (test 3)", None), ("beside: from 2022 only, sized on those days", "2022-01-01")):
        x = D if s is None else D[D.day >= s]
        def cd(version, coin_list, x=x): W, _ = bt.version_books(version); return x[x.book.isin(W)].copy(), W
        bt.coin_days = cd
        with tempfile.TemporaryDirectory() as tmp: B = {"v28": pb.Book(portfolio=pl.live_file("v28", tmp, coins)), "v8": pb.Book()}
        z = {k: pl.at_same_risk(v, pl.COSTS) for k, v in B.items()}; d = {k: v[0].daily() for k, v in z.items()}; r = pl.lead(d["v28"], d["v8"]); out[n] = {"answer": pl.choice_answer(r), **r, **{k: {**pb.measures(v), "by_year": {int(y): round(float((1 + g).prod() - 1), 4) for y, g in v.groupby(v.index.year)}} for k, v in d.items()}}; pd.DataFrame(d).to_csv(T / f"test3_daily{'' if s is None else '_from_2022'}.csv.gz", float_format="%.8g"); print(n, json.dumps(out[n], default=str), flush=True)
    (T / "test3_whole.json").write_text(json.dumps(out, indent=1, default=str) + "\n"); print("committed", out["committed"])
if __name__ == "__main__": {"t2": t2, "days": days, "t3": t3}[what]()
