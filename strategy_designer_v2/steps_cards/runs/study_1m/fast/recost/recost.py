"""What would step 6 answer at the cost we MEASURED? (asked by the study session, 25 December; no backtest)   VENV_PYTHON -W ignore recost/recost.py prove | engine | read   -> recost/prove.csv, engine.json, recost.csv, tables.md
Written before any answer at our cost is opened; expected numbers: EXPECTED.md. ONE reading, counted as one variant.
RECORDS: the common records remade in full (whole/days/*, listed by whole/together.csv) and those that were complete already (pull/tables/stale.csv, missing = 0; their own chart_bars.csv.gz, read by name, book_days). Only the coins of common_record_coins(), checked.
CHARGE: a coin-day's return after costs, ret; traded = share of the account traded that day. At another cost: ret + traded x (engine's charge - the other charge). Engine: config/cost_model.json, kraken futures, 5 bps + the coin's slippage, a side. OURS: spread/by_coin.csv, by coin and year, 250 USD, fee in. Before 2022 nothing is measured: WAY 1 = the figure of 2022, or of the coin's first year measured; WAY 2 = the engine's own charge. Neither chooses: a turn in one way only is called "depends on the way". ZERO: no cost at all.
STEP 6, today's rule and its own functions (check_profitability.sharpe, calmar_parts, rule.yaml): each day the mean over the coins there, on the days whose day before is in the regime the idea names; Sharpe; minus holding (the same coin-days, closes of the daily files, no cost); the lowest Sharpe with one window out; Calmar. Trades a day does not depend on cost: the record's own.
prove: at the engine's own charge, the figures of the record's own step 6 must come back. engine: the engine itself, in the copy outside this clone, with ANOTHER charge for three coins, against the same days re-charged here.
MONEY BY YEAR (2022, 2025, 2026 to 08-31): the book's mean day, engine's charge and ours; "changes side" = its sign changes.
FOR COST ALONE: refused at the engine's charge, passes with no cost. GOOD: step 5 confirmed, passes at both ways of ours.
PEPE (found while proving, before any answer at our cost): the bars file rounds its close to 6 decimals, so its "traded" is overstated and holding's return false. Holding is read from the daily price files. Its traded is made again from the position, the gain and the true close on daily records and on those with a chart file; on the 19 remade records of shorter bars it cannot be: read as it is and halved (it was overstated by 3 to 90 of 100 on ten records that can be checked), and said if an answer depends on it.
Why this can't leak: finished records on past windows; costs are put on trades already made; nothing is chosen, no line is moved."""
import gzip, json, os, re, sys, hashlib
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; F = H.parent; S = H.parents[3]; R = S.parents[1]; os.environ["PRICE_SERIES"] = "spot"
sys.path[:0] = [str(S / "06_profitability/helper"), str(S / "common"), str(S / "runs/f4_live_backtest"), str(F / "learning")]
import check_profitability as cp, coins as cn, regime as rg; from live_backtest import book_days
COINS = cn.common_record_coins(); NINE = "ALGO ATOM BCH CRV DOT FIL GRT LDO PEPE".split(); RULE = dict(re.findall(r"^(\w+): ([\d.]+)", (S / "06_profitability/helper/rule.yaml").read_text(), re.M)); RULE = {k: float(v) for k, v in RULE.items()}
W = json.loads((S / "04_backtest/windows/research_2016.json").read_text()); assert W[-1]["test"]["end"] <= "2026-08-31"; WI = pd.Series({d: k for k, w in enumerate(W, 1) for d in pd.date_range(w["test"]["start"], w["test"]["end"])})
C = json.loads((R / "trading-bot/config/cost_model.json").read_text())["kraken"]["futures"]; ENG = {c: (C["fee_bps"] + C["slippage_bps"].get(c + "USD", C["slippage_bps"]["default"])) / 1e4 for c in COINS}
M = pd.read_csv(F / "spread/by_coin.csv", index_col=0)[["2022", "2023", "2024", "2025", "2026"]].map(lambda v: float(v.split("±")[0]) / 1e4 if isinstance(v, str) else np.nan).bfill(axis=1); OWN = {(c, int(y)): M.loc[c, y] for c in COINS for y in M}; assert not any(np.isnan(v) for v in OWN.values())
def records():
    T = pd.read_csv(F / "whole/together.csv"); s = pd.read_csv(F / "pull/tables/stale.csv").set_index("key"); P = S / "orchestration/combine/portfolios"; bk = lambda v: {b["key"] for b in json.loads((P / v / "portfolio.json").read_text())["books"]}; v8, v28, held = bk("v8"), bk("v28"), gzip.open(P / "v28/honest.held.json.gz", "rt").read(); L = []; nm = {}
    for f in (F / "whole").glob("[A-Z]*.csv"):
        d = pd.read_csv(f)
        for c in ("name", "n"):
            if c in d and "key" in d: nm.update({(f.stem, k): (f"{int(v):02d}" if c == "n" else str(v)) for k, v in zip(d.key, d[c])})
    for r in T.itertuples():
        f = next((p for n in (r.key, r.key[:200], nm.get((r.part, r.key))) if n and (p := F / "whole/days" / r.part / f"{n}.csv.gz").exists()), None); L.append({"key": r.key, "bar": r.bar, "file": f, "from": r.part})
    t = T.set_index("key"); L = [{**x, "now": {"step5": t.loc[x["key"], "step5 now"], "step6": t.loc[x["key"], "step6 now"], "sharpe": t.loc[x["key"], "sharpe now"], "calmar": t.loc[x["key"], "calmar now"], "hold": t.loc[x["key"], "less holding now"]}} for x in L]
    for k in s.index[s.missing == 0]: r, i = k.split("__", 1); L.append({"key": k, "bar": s.bar[k], "file": S / "04_backtest" / r / "common/backtests" / i, "from": "complete", "now": None})
    for x in L:
        r, i = x["key"].split("__", 1); j = json.loads((S / "orchestration/common_record" / r / f"{i}.json").read_text()); m = {q["measure"]: q for q in j["step6"]["measures"]}; x["trades"] = m.get("trade_frequency_min", {}).get("value", 0); x["in"] = " ".join(n for n, b in (("v8", x["key"] in v8), ("v28", x["key"] in v28), ("replay", x["key"] in held)) if b)
        x["regime"] = rg.regime_name(next((l for l in (S / j["plan"]).read_text().splitlines() if l.startswith("Regime:")), "Regime:")[7:].split("(")[0])
        if x["now"] is None: v = lambda n: m.get(n, {}).get("value"); x["now"] = {"step5": j["step5"]["status"], "step6": "profitable enough" if all(q["passed"] for n, q in m.items() if n != "avg_daily_return_min") else "not profitable enough", "sharpe": v("sharpe_min"), "calmar": v("calmar_min"), "hold": v("sharpe_vs_hold_min")}
    return L
_px = {}
def hold(c):
    if c not in _px: d = pd.read_csv(R / f"trading-bot/local_data/kraken_{c}USD_1d.csv", usecols=["timestamp", "close"], parse_dates=["timestamp"]).set_index("timestamp").close; _px[c] = d[~d.index.duplicated()].pct_change()
    return _px[c]
_rg = {}
def inside(c, bar, name):
    if (c, bar, name) not in _rg: b = rg.bar_states(c + "USD", bar); x = rg.in_regime(b, name); _rg[c, bar, name] = x.groupby(x.index.normalize()).last()
    return _rg[c, bar, name]
def load(x, half=1.):
    f = x["file"]; d = book_days(f, COINS) if f.is_dir() else pd.read_csv(f, parse_dates=["day"]); d = d.rename(columns={"traded": "turn"})[["day", "coin", "ret", "prev_pos", "turn"]].dropna(subset=["ret"]); d["coin"] = d.coin.str.removesuffix("USD"); assert set(d.coin) <= set(COINS), x["key"]
    d["w"] = d.day.map(WI); d = d[d.w.notna()]; d["y"] = d.day.dt.year; d["hold"] = np.nan
    for c, g in d.groupby("coin"): d.loc[g.index, "hold"] = hold(c).reindex(g.day).to_numpy()
    p = d.coin == "PEPE"
    if x["bar"] == "1d": q = d[p].sort_values("day"); d.loc[q.index, "turn"] = (q.groupby("w").prev_pos.shift(-1) - q.prev_pos * (1 + q.hold) / (1 + q.ret)).abs().fillna(0)
    elif f.is_dir():
        b = pd.read_csv(f / "chart_bars.csv.gz"); b = b[b.coin == "PEPEUSD"].copy(); s = pd.read_csv(R / f"trading-bot/local_data/kraken_PEPEUSD_{x['bar']}.csv", usecols=["timestamp", "close"]); b["t"] = pd.to_datetime(b.timestamp); b["c"] = pd.Series(s.close.to_numpy(), pd.to_datetime(s.timestamp)).reindex(b.t).to_numpy(); b["position"] = b.position.fillna(0); g = b.groupby("window")
        t = (b.position - g.position.shift(1) * (1 + g.c.pct_change(fill_method=None)) / (1 + g.value.pct_change())).abs().fillna(b.position.abs()).groupby(b.t.dt.normalize()).sum(); d.loc[p, "turn"] = t.reindex(d.day[p]).to_numpy()
    else: d.loc[p, "turn"] *= half
    x["traded"] = float(d.turn.mean())
    if x["regime"]:
        k = pd.Series(False, index=d.index)
        for c, g in d.groupby("coin"): k.loc[g.index] = inside(c, x["bar"], x["regime"]).reindex(pd.DatetimeIndex(g.sort_values("day").groupby("w").day.shift(1).reindex(g.index).fillna(g.day - pd.Timedelta(days=1))), fill_value=False).to_numpy()
        d = d[k].copy()
    e = d.coin.map(ENG).to_numpy(); o = np.array([OWN[c, max(y, 2022)] for c, y in zip(d.coin, d.y)]); t = d.turn.to_numpy(); d["E"] = d.ret; d["1"] = d.ret + t * (e - o); d["2"] = d.ret + t * (e - np.where(d.y < 2022, e, o)); d["0"] = d.ret + t * e; return d
def judge(d, c, trades):
    g = d.groupby("day"); r = g[c].mean(); h = g.hold.mean().dropna(); w = WI.reindex(r.index).to_numpy(); a = r.to_numpy(); v = {"sharpe_min": cp.sharpe(a), "sharpe_vs_hold_min": cp.sharpe(a) - cp.sharpe(h.to_numpy()), "leave_one_window_out_sharpe_min": min(cp.sharpe(a[w != k]) for k in np.unique(w)), "calmar_min": cp.calmar_parts(a)[2], "trade_frequency_min": trades}
    return v, [k for k in v if not (v[k] >= RULE[k] if k == "trade_frequency_min" else v[k] > RULE[k])]
NAME = {"sharpe_min": "Sharpe", "sharpe_vs_hold_min": "minus holding", "leave_one_window_out_sharpe_min": "one window out", "calmar_min": "Calmar", "trade_frequency_min": "trades a day"}
def prove():
    L = []
    for x in records():
        if x["file"] is None: print("no day file", x["from"], x["key"]); continue
        d = load(x); v, bad = judge(d, "E", x["trades"]); n = x["now"]; L.append({"key": x["key"], "bar": x["bar"], "from": x["from"], "regime": x["regime"], "step6 its own": n["step6"], "here": "profitable enough" if not bad else "not profitable enough", "gap Sharpe": v["sharpe_min"] - n["sharpe"], "gap Calmar": v["calmar_min"] - n["calmar"] if n["calmar"] == n["calmar"] else np.nan, "gap minus holding": v["sharpe_vs_hold_min"] - n["hold"] if n["hold"] == n["hold"] else np.nan})
    P = pd.DataFrame(L); P.to_csv(H / "prove.csv", index=False); g = ["gap Sharpe", "gap Calmar", "gap minus holding"]; q = P.assign(kind=np.where(P["from"] == "complete", "complete before", "remade") + np.where(P.regime == "", ", every day", ", a regime's days")); print(len(P), "records"); print(q.groupby("kind")[g].agg(lambda z: z.abs().max()).round(4).to_string()); print(q.groupby("kind")[g].agg(lambda z: z.abs().median()).round(5).to_string()); print("answers not the same:", int((P["step6 its own"] != P.here).sum())); print(P[(P["step6 its own"] != P.here) | (P["gap Sharpe"].abs() > .02)].to_string())
def engine():
    """in the copy only (/root/whole/lean): the busiest hourly record, BTC, CRV, GRT, windows 19 to 32, by the engine at its own charge and at 4, 8, 2 bps of slippage; the same change made here from traded"""
    import shutil, subprocess, tempfile; CS = Path("/root/whole/lean") / S.relative_to(R); sys.path.insert(0, str(CS / "orchestration/common_record/helper")); [sys.modules.pop(m, None) for m in ("coins", "regime")]; import common_record as cr
    run, i = "night4_volumehour_run", "028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h"; cfg = cr.find_plan(run, i, CS)[0].with_name(i + "_config.json"); f = CS.parents[1] / "trading-bot/config/cost_model.json"; was = f.read_text(); new = {"BTC": 4., "CRV": 8., "GRT": 2.}; D = {}
    try:
        for lab in ("own", "other"):
            if lab == "other": m = json.loads(was); m["kraken"]["futures"]["slippage_bps"].update({c + "USD": v for c, v in new.items()}); f.write_text(json.dumps(m, indent=2))
            o = Path("/root/whole/warm") / lab; shutil.rmtree(o, ignore_errors=True); o.mkdir(parents=True); (o / "config.json").write_bytes(cfg.read_bytes())
            for c in new: ks = [k for k in range(19, 33)]; ok, bad = cr.rb.run_part(sys.executable, cfg, cr.rb.protocol(sys.executable, c + "USD", "1h", None, [W[k - 1] for k in ks], [q + "USD" for q in COINS]), ks, o / f"{c}USD", o / f"{c}USD/windows"); print(lab, c, len(ok), "windows", [b[:2] for b in bad][:2], flush=True)
            subprocess.run([sys.executable, str(CS / "04_backtest/helper/chart_files.py"), str(o)], check=True, capture_output=True); D[lab] = book_days(o, COINS).dropna(subset=["ret"]).set_index(["day", "coin"])
    finally: f.write_text(was)
    a, b = D["own"], D["other"]; c = a.index.get_level_values("coin").str[:-3]; mine = a.ret + a.turn * (np.array([ENG[q] for q in c]) - np.array([(5 + new[q]) / 1e4 for q in c])); L = []
    for q in new: k = c == q; e, z, y = b.ret[k], mine[k], a.ret[k]; L.append({"coin": q, "days": int(k.sum()), "engine's charge, bps": 1e4 * ENG[q], "other": 5 + new[q], "Sharpe own": cp.sharpe(y), "Sharpe other, by the engine": cp.sharpe(e), "Sharpe other, made here": cp.sharpe(z), "change of the sum, engine, points": 100 * (e - y).sum(), "made here": 100 * (z - y).sum()})
    print(pd.DataFrame(L).round(4).to_string()); (H / "engine.json").write_text(json.dumps(L, indent=1) + "\n")
def read():
    L = []
    for x in records():
        d = load(x); o = {"key": x["key"], "bar": x["bar"], "in": x["in"], "regime": x["regime"], "step5": x["now"]["step5"], "from": x["from"], "traded a coin-day": x["traded"]}
        for w in "E120":
            v, bad = judge(d, w, x["trades"]); o |= {f"{NAME[m]} {w}": z for m, z in v.items() if m != "trade_frequency_min"} | {f"pays {w}": not bad, f"fails {w}": ", ".join(NAME[m] for m in bad)}
        b = d.groupby("day")[["E", "1", "0"]].mean(); o |= {f"{y} {w}": 1e4 * float(b[w][b.index.year == y].mean()) for y in (2022, 2025, 2026) for w in "E10"}; t = d.turn.sum(); o |= {"charge E": 1e4 * float((d["0"] - d.E).sum() / t), "charge 1": 1e4 * float((d["0"] - d["1"]).sum() / t)}
        if x["bar"] != "1d" and not x["file"].is_dir(): d = load(x, .5); o["pays with PEPE halved"] = " ".join(str(not judge(d, w, x["trades"])[1]) for w in "12"); o["PEPE matters"] = o["pays with PEPE halved"] != f"{o['pays 1']} {o['pays 2']}"
        L.append(o)
    T = pd.DataFrame(L); T.round(4).to_csv(H / "recost.csv", index=False); print(len(T), "records read")
def stress():
    """after the answers (added 2026-12-25): the records that turn, at 1.0 to 1.5 times our cost (way 1): where do they fall back? Not a second reading: nothing is counted from it"""
    T = pd.read_csv(H / "recost.csv"); K = set(T.key[~T["pays E"] & (T["pays 1"] | T["pays 2"])]); L = []
    for x in records():
        if x["key"] not in K: continue
        d = load(x); o = {"record": x["key"].split("__")[1]}
        for m in (1, 1.05, 1.1, 1.15, 1.2, 1.3, 1.5): d["x"] = d["0"] - m * (d["0"] - d["1"]); o[f"x {m}"] = ", ".join(NAME[b] for b in judge(d, "x", x["trades"])[1]) or "pays"
        L.append(o)
    print(pd.DataFrame(L).to_string()); (H / "stress.json").write_text(json.dumps(L, indent=1) + "\n")
if __name__ == "__main__": {"prove": prove, "engine": engine, "read": read, "stress": stress}[sys.argv[1]]()
