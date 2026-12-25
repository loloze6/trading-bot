"""Dig 18, pull: the bot on whole records (asked by the study session, 25 December 06:05 Paris; an observation, no portfolio is made from it).   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore pull/whole.py a | proof | b
Written before any figure is read.
a: the replay without hindsight, the SAME strategies and weights at each date as the committed one, on whole records (common record + /root/pull/fill), beside the committed one: Sharpe and gain by year, spot prices.  -> tables/whole_a.csv
proof: a common record read back through this file's own way in (days only, value rebuilt from the daily returns) gives the boxes, t and daily returns of the shared code.
b: today's rules on whole records (common record + fill + fill_all): (1) who is chosen among v28's 283 candidates (combine/update.select, untouched); (2) the honest figure: portfolio_rule_judge on its 229 books, every step remade.  -> tables/whole_b.json, whole_b_who.csv
Shared code is not changed: only the function that reads a common record's days is replaced in this process, by the same rows plus the missing windows; the judge's pickles go to /root/pull/judge_whole.
NOT remade, said beside the result: step 5's "confirmed" on each common record (it needs every bar's forecast, not kept for the old windows) and step 6 on the research record (another record, its own coins).
Known small differences of a filled window: the position at its very last close is not known (it earns nothing inside the window), taken equal to the day before's.
Why this can't leak: finished plans on past windows; the rules at step k read windows 1 to k only, as in the judge; nothing after 2026-08-31 exists in the windows."""
import os, sys, warnings; warnings.filterwarnings("ignore"); what = sys.argv[1]; os.environ["PRICE_SERIES"] = "spot"; os.environ.setdefault("STUDY_CACHE", "/root/study_cache"); os.environ["PORTFOLIO_RULE_JUDGE_CACHE"] = "/root/pull/judge_whole" if what == "b" else "/root/study_cache/judge"
import gzip, json, time; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; FA = HERE.parent; sys.path[:0] = [str(FA.parent), str(FA)]; T = HERE / "tables"; O = Path("/root/pull")
import replay_days as rd, joined_replay as jo
jr, bt, cn, up, STEPS = rd.jr, rd.bt, rd.cn, rd.jr.up, rd.STEPS; bx, cb = jr.bx, jr.cb; W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text()); V = STEPS / "orchestration/combine/portfolios/v28"
WI = pd.Series({q: i + 1 for i, y in enumerate(W) for q in pd.date_range(y["test"]["start"], y["test"]["end"])}); assert WI.index.max() <= pd.Timestamp("2026-08-31")
CO = [c + "USD" for c in cn.common_record_coins()]; DIR = {str(up.record_dir(r)): k for k, r in jr.ROWS.items() if up.has_common_record(r)}; HOUR = {"1d": 0, "4h": 20, "1h": 23}
sh = lambda x: float(x.mean() / x.std() * 365 ** .5)
def rebuilt(d, bar):
    """rows of lib.coin_days from the days kept (ret, prev_pos): the value from the returns, the position at a close = the next day's prev_pos"""
    d = d.reset_index()[["day", "coin", "ret", "prev_pos"]].sort_values(["coin", "day"]); d["w"] = d.day.map(WI); first = d.groupby(["coin", "w"], as_index=False).day.min(); first["day"] -= pd.Timedelta(days=1); d = pd.concat([first.assign(ret=0., prev_pos=np.nan), d]).sort_values(["coin", "w", "day"])
    g = d.groupby(["coin", "w"]); d["value"] = 1000 * (1 + d.ret.fillna(0)).groupby([d.coin, d.w]).cumprod(); d["position"] = g.prev_pos.shift(-1).fillna(d.prev_pos).fillna(0.); d["window"] = "w" + d.w.astype(int).astype(str)
    t = d.day + pd.Timedelta(hours=HOUR[bar]); d["timestamp"] = t.dt.strftime("%Y-%m-%d" if bar == "1d" else "%Y-%m-%d %H:%M:%S"); return d[["coin", "window", "day", "timestamp", "position", "value"]]
def missing(k):
    f = [p for p in (O / "fill" / f"{jo.name(k)}.pkl", O / "fill_all" / f"{jo.name(k)}.pkl") if p.exists()]; f = [x for x in (pd.read_pickle(p)[0] for p in f) if x is not None]; return pd.concat(f) if f else None
OLD, OLDR = bx.coin_days, bx.day_regimes
def coin_days(record):
    b = OLD(record); k = DIR.get(str(Path(record)))
    if k is None or b is None: return b
    m = missing(k); b["filled"] = False
    if m is None: return b
    n = rebuilt(m, jr.ROWS[k]["bar"]).assign(filled=True); have = set(zip(b.coin, b.window)); n = n[[z not in have for z in zip(n.coin, n.window)]]; return pd.concat([b, n], ignore_index=True).sort_values(["coin", "window", "day"], ignore_index=True)
def day_regimes(b, record, data=bx.DATA):
    if "filled" not in b or not b.filled.any(): return OLDR(b, record, data)
    y = b[b.filled]; return pd.concat([OLDR(b[~b.filled], record, data), OLDR(y[["coin", "window", "day", "timestamp", "position", "value"]], record, data)]).reindex(b.index)
def patch(): bx.coin_days = coin_days; bx.day_regimes = day_regimes; jr.coin_days = coin_days
def proof():
    held = json.load(gzip.open(V / "honest.held.json.gz"))["distinct_bets"]["31"]; ks = [next(k for k in held if jr.ROWS[k]["bar"] == b) for b in HOUR if any(jr.ROWS[k]["bar"] == b for k in held)]
    for k in ks:
        r = up.record_dir(jr.ROWS[k]); a = OLD(r); d = bt.book_days(r, [c.removesuffix("USD") for c in a.coin.unique()]).set_index(["day", "coin"])[["ret", "prev_pos"]]; b = rebuilt(d, jr.ROWS[k]["bar"]); q = lambda b: b.assign(reg=OLDR(b, r), nx=b.groupby(["coin", "window"]).value.shift(-1) / b.value - 1)
        a, b = q(a.reset_index(drop=True)), q(b.reset_index(drop=True)); j = a.merge(b, on=["day", "coin", "window"], suffixes=("", "_n"), how="outer", indicator=True); m = j._merge == "both"; last = j.nx.isna(); s = m & ~last
        print(jr.ROWS[k]["bar"], k[-45:], "coin-days", len(a), "both", int(m.sum()), "| largest gap next return", float((j.nx - j.nx_n).abs().max()), "| position, last closes apart", float((j.position - j.position_n)[s].abs().max()), "| regimes that differ", int((j.reg.fillna("-") != j.reg_n.fillna("-"))[m].sum()))
def table(A, B):
    P = {"2018-21": ("2018", "2021"), "2022-24": ("2022", "2024"), "2025-26": ("2025", "2026"), "2022-26": ("2022", "2026"), "all": ("2018", "2026")} | {str(y): (str(y),) * 2 for y in range(2018, 2027)}
    return pd.DataFrame([{"years": p, "Sharpe: committed, whole": f"{sh(A[a:b]):.2f}, {sh(B[a:b]):.2f}", "bps a day: committed, whole": f"{1e4 * A[a:b].mean():.2f}, {1e4 * B[a:b].mean():.2f}", "swing a day": f"{1e4 * A[a:b].std():.1f}, {1e4 * B[a:b].std():.1f}", "link of the two": round(float(A[a:b].corr(B[a:b])), 2)} for p, (a, b) in P.items()])
def a():
    assert not json.loads((T / "complete.json").read_text())["spot"]["number of holes"], "holes"
    held = json.load(gzip.open(V / "honest.held.json.gz"))["distinct_bets"]; alls = sorted(DIR.values()); jr._dw = WI; o = {"committed": [], "whole": []}
    for k, hs in held.items():
        k = int(k); w = jr.weights(hs, None, "erc", frozenset(range(1, k + 1)), alls); s, z = W[k]["test"]["start"], W[k]["test"]["end"]
        for h, v in w.items():
            d = pd.read_pickle(O / "days" / f"{jo.name(h)}.pkl"); m = O / "fill" / f"{jo.name(h)}.pkl"; m = pd.read_pickle(m)[0] if m.exists() else None
            for n, x in (("committed", d), ("whole", d if m is None else pd.concat([d, m]))): i = x.index.get_level_values("day"); x = x[(i >= s) & (i <= z)].fillna(0) * v; o[n].append(x.assign(bar=jr.ROWS[h]["bar"]).reset_index())
    D, G = {}, {}
    for n, x in o.items():
        x = pd.concat(x); eng = x.coin.map({c: bt.engine_cost(c.removesuffix("USD")) for c in x.coin.unique()}); x["net"] = x.ret + x.turn * eng - x.turn * 9.5e-4 * .82 - x.prev_pos.clip(lower=0) * .000237; x.to_pickle(O / f"whole_a_{n}.pkl"); N = x.groupby("day").coin.nunique(); D[n] = x.groupby("day").ret.sum() / N; G[n] = x.groupby("day").net.sum() / N; G[n + " by bar"] = x.groupby(["day", "bar"]).net.sum().unstack().fillna(0).div(N, axis=0)
    ref = pd.read_csv(V / "honest.daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; print("committed against honest.daily: largest gap", float((D["committed"] - ref).abs().max())); old = pd.read_csv(FA / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]["2018":"2021"]; print("own costs against bot_daily to 2021: link", round(float(old.corr(G["committed"])), 4), "Sharpe", round(sh(old), 2), round(sh(G["committed"][:"2021"]), 2))
    R = []
    for n, s in (("the engine's costs, as in honest.json", D), ("own costs (9.5 bps x 0.82, funding 2.37 bps a day held)", G)): t = table(s["committed"], s["whole"]); t.insert(0, "costs", n); R.append(t)
    for b in ("1d", "4h", "1h"): t = table(G["committed by bar"][b], G["whole by bar"][b]); t.insert(0, "costs", f"own costs, {b} only"); R.append(t)
    R = pd.concat(R); R.to_csv(T / "whole_a.csv", index=False); print(R.to_string()); print("at a 20 % worst fall, 2018-2026:", {n: up.at_fall(D[n]) for n in D}, "to 2021", {n: up.at_fall(D[n][:"2021"]) for n in D})
def b():
    assert "\nEND" in (O / "fill_all.log").read_text() and not json.loads((T / "complete.json").read_text())["spot"]["number of holes"]; patch(); t0 = time.time(); p = json.loads((V / "portfolio.json").read_text()); PA = up.parts_of("v28"); rows = jr.ROWS
    o = {}; R = []; old = {x["key"]: x["weight"] for x in p["books"]}
    for n in ("committed", "whole"):
        if n == "committed": bx.coin_days, bx.day_regimes = OLD, OLDR
        else: patch()
        c, w, _, _, log = up.select(p["candidates"], rows, parts=PA); why = {l.split(": ")[-1]: l.rsplit(": ", 1)[0] for l in log}; o[n] = w; day, _ = cb.portfolio(w, rows, "common"); print(n, len(w), "chosen; in v28", len(set(w) & set(old)), "Sharpe on all windows", round(cb.sharpe(day), 3), f"{time.time() - t0:.0f} s", flush=True)
        for k in p["candidates"]: R.append({"records": n, "book": k, "bar": rows[k]["bar"], "in v28": k in old, "chosen": k in w, "weight": round(w.get(k, 0), 4), "v28 weight": old.get(k, 0), "why not": why.get(k, "")})
    pd.DataFrame(R).to_csv(T / "whole_b_who.csv", index=False); patch(); keys = jr.universe(p["made_utc"]); assert len(keys) == 229; jr.build_cache(sorted(DIR.values()), 4); res, S = jr.judge(["distinct_bets"], keys, 0, None, 3); r = res["rules"]["distinct_bets"]; h = r.pop("held_by_step"); old_h = json.load(gzip.open(V / "honest.held.json.gz"))["distinct_bets"]
    out = {"committed": json.loads((V / "honest.json").read_text())["rules"]["distinct_bets"]["figures"], "whole": r["figures"], "held mean": r["held_mean"], "admitted mean": r["admitted_mean"], "same strategies held, by step": {k: f"{len(set(v) & set(old_h[str(k)]))} of {len(old_h[str(k)])} and {len(v)}" for k, v in h.items()}, "optimal": r["all_solved_to_optimality"]}; (T / "whole_b.json").write_text(json.dumps(out, indent=1, default=str) + "\n"); S[("distinct_bets", 0)].to_pickle(O / "whole_b_daily.pkl"); (O / "whole_b_held.json").write_text(json.dumps(h)); print(json.dumps(out, indent=1, default=str))
    ref = pd.read_csv(V / "honest.daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; print(table(ref, S[("distinct_bets", 0)]).to_string())
if __name__ == "__main__": pd.set_option("display.width", 300); pd.set_option("display.max_columns", 30); {"a": a, "b": b, "proof": proof}[what]()
