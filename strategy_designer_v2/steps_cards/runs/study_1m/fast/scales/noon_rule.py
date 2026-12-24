"""What would the rule "a daily strategy must also earn at another closing hour" have cost or brought to the replay's book? Asked by the study session (2026-12-24, 03:40 Paris); proposed to nobody but the operator.
  VENV_PYTHON noon_rule.py run | judge      -> ~/noon_rule/<strategy>.csv.gz (outside git); noon_rule.json, .md      (run: resumable, a strategy at a time)
How: the 75 daily strategies the replay ever held, plans unchanged, by the bot's own engine in a private copy (midnight.py's way), on Kraken spot days closing at 12 h UTC, 25 coins, every window from the first to the
last before it was last held. 12 h alone: the farthest from midnight, the hour the study already used; none is searched.
  Not run twice (to save an hour; decided before any result, 04:00 Paris): windows 1 to 18 of the six strategies of midnight.py and midnight_more.py (the same runs), and the windows held from 2022 (../../noon/, on
  the joined prices the bot trades: another price source for those windows only, said in the result).
RULES, written before any result of this file (2022 to 2026-08 opened by the study session for this measure; days after 2026-08-31 never read):
- At each window, a daily strategy the replay holds is KEPT only if on the windows BEFORE (its noon days, 9.5 bps x 0.82 a trade, usual funding) it passes. Rule A: it earned at noon (average day above 0). Rule B: its noon
  Sharpe is at least half its midnight Sharpe on the same days. No noon day before: kept. 4 h and 1 h strategies untouched. No strategy is let in for one that is left out (the replay's choice is not made again): a limit.
- The weights of those left are made again by the replay's own function on the windows before. If none is left: nothing is held.
- Read: Sharpe of the whole book, without the rule, with A, with B, 2018-09 to 2026-08 on spot, by year, and from 2022 on the prices the bot trades (../../joined/). Difference with its 5 to 95 of 100 (30-day blocks
  drawn again, 1,000 times). WORTH PROPOSING if the difference is at least +0.1 on the whole AND not below 0 from 2022 on traded prices; COSTS if under -0.1; else CHANGES NOTHING.
- Which strategies hang on midnight in BOTH periods (to 2021; from 2022, noon_lines.py): LEANS in a period if it earns at midnight and its noon Sharpe is under half of it. Beside the count, the one expected if the two periods
  had nothing to do with each other: a strategy that truly hangs on an hour does it in both.
- Control: as many daily strategies left out at each window, but drawn at random, 200 times: where does the rule stand among them. A rule that does no better than chance selects nothing.
- Expected: A leaves out 1 strategy in 10, changes nothing (within 0.1); B leaves out 1 in 4 and costs a little.
- Caution: every strategy was confirmed at midnight on all years, those after included; so the book without the rule is flattered, and a rule that removes some of the luck can look like a cost. Read with that in mind.
Why this can't leak: at window k+1 the rule reads windows 1 to k; a noon day is used from its close; no price after 2026-08-31 is in the folder (asserted)."""
import gzip, json, os, shutil, subprocess, sys, time, warnings; warnings.filterwarnings("ignore")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("STUDY_CACHE", os.path.expanduser("~/study_cache"))
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import midnight as N; B = N.B; ROOT = Path.home() / "replica_noon"; OUT = Path.home() / "noon_rule"; JOBS = OUT / "jobs.json"; END = "2026-08-31"; ST = B.HERE.parents[1]
def jobs():      # in a process of its own: it reads the real repository
    sys.path.insert(0, str(ST)); import replay_days as rd, common_record as cr; jr = rd.jr; H = json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; last, n = {}, {}
    for s, hs in H.items():
        for h in hs:
            if jr.ROWS[h]["bar"] == "1d": last[h] = max(last.get(h, 0), int(s)); n[h] = n.get(h, 0) + 1
    import midnight_more as X, joined_replay as jo; six = [N.K] + X.KS; held = {k: ws for k, ws, _ in jo.jobs()}; have = lambda h, z: sorted({w for w in held.get(h, []) if w <= z} | (set(range(1, 19)) if h in six else set()))
    OUT.mkdir(exist_ok=True); JOBS.write_text(json.dumps([{"k": h, "plan": str(cr.find_plan(jr.ROWS[h]["run"], jr.ROWS[h]["id"])[0]), "to": last[h], "have": have(h, last[h])} for h in sorted(last, key=lambda h: (-n[h], h))]))
def folder(COINS):
    import yaml; d = ROOT / "trading-bot/local_data"; d.mkdir(exist_ok=True); cov = {}; assert not {"ICP", "CVX", "QNT", "MANA"} & set(COINS)
    for c in COINS:
        f = N.REAL / f"kraken_{c}USD_1h.csv"
        if not f.exists(): continue
        h = pd.read_csv(f); cols = list(h.columns); h.index = pd.to_datetime(h.timestamp); h = h[~h.index.duplicated()].sort_index()[:END + " 23:59"]
        if h.empty: continue
        a = {k: "sum" for k in cols if k not in ("timestamp", "close_time")} | {"open": "first", "high": "max", "low": "min", "close": "last"}; x = h.apply(lambda s: pd.to_numeric(s, errors="coerce") if s.name not in ("timestamp", "close_time") else s).resample("24h", offset="12h").agg(a).dropna(subset=["close"])
        x = x[x.index + pd.Timedelta("24h") <= pd.Timestamp(END) + pd.Timedelta("1D")]; x["number_of_trades"] = x.number_of_trades.astype(int); x["timestamp"] = x.index.strftime("%Y-%m-%d"); x["close_time"] = x.timestamp + " 23:59:59.999"; assert x.index.max() < pd.Timestamp("2026-09-01")
        x[cols].to_csv(d / f"kraken_{c}USD_1d.csv", index=False); cov[f"kraken_{c}USD_1d.csv"] = [{"start": None, "end": END, "source": "Kraken spot hours, for this check", "recorded": "2026-12-24"}]
    (d / "coverage.yaml").write_text(yaml.safe_dump({"files": cov})); return [k.split("_")[1][:-3] for k in cov]
def run():
    if not JOBS.exists(): subprocess.run([sys.executable, __file__, "jobs"], check=True)
    if not ROOT.exists(): ROOT.mkdir(); subprocess.run(f"cd {Path.home()}/replica && tar cf - --exclude=local_data . | tar xf - -C {ROOT}", shell=True, check=True)
    B.REP = ROOT; B.RS = ROOT / "strategy_designer_v2/steps_cards"; cr, bt = B.engine(); W = json.loads(cr.WINDOWS.read_text()); have = folder(cr.coins.common_record_coins()); py = sys.executable; t0 = time.time(); todo = [j for j in json.loads(JOBS.read_text()) if not (OUT / f"{B.name(j['k'])}.csv.gz").exists()]
    def call(a):
        cfg, dest, c, ws = a; s = f"{c}USD"; ok, bad = cr.rb.run_part(py, cfg, cr.rb.protocol(py, s, "1d", None, [W[w - 1] for w in ws], [f"{x}USD" for x in have]), ws, dest / s, dest / s / "windows"); return len(ok), bad
    with ThreadPoolExecutor(4) as pool:
        for i, j in enumerate(todo, 1):
            t = time.time(); plan = Path(j["plan"]); cfg = plan.with_name(plan.stem + "_config.json"); dest = ROOT / "raw" / B.name(j["k"]); shutil.rmtree(dest, ignore_errors=True); dest.mkdir(parents=True); (dest / "config.json").write_bytes(cfg.read_bytes())
            per = cr.coin_windows(W, have, cr.coins.usable, cr.coins.plan_warmup(py, cfg, "1d"), None, "1d"); A = [(cfg, dest, c, [w for w in per[c][0] if w <= j["to"] and w not in j["have"]]) for c in have]; R = list(pool.map(call, [a for a in A if a[3]])); n = sum(r[0] for r in R); bad = [b for r in R for b in r[1]]
            if n: subprocess.run([py, str(B.RS / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True); d = bt.book_days(dest, have); assert d.day.max() <= pd.Timestamp(END)
            else: d = pd.DataFrame(columns=["day", "coin", "window", "ret", "prev_pos", "turn"])
            f = OUT / f"{B.name(j['k'])}.csv.gz"; d.to_csv(f.with_suffix(".tmp"), index=False, float_format="%.7g", compression="gzip"); f.with_suffix(".tmp").replace(f); shutil.rmtree(dest); print(i, len(todo), j["k"][:60], f"{n} coin-windows, {time.time() - t:.0f} s, not run {len(bad)}", bad[:1], f"| {(time.time() - t0) / 60:.0f} min", flush=True)
def _w(q): return _JR.weights(list(q[1]), None, "erc", frozenset(range(1, q[0] + 1)), _ALLS)      # one book's weights, in a process of the pool
def judge():
    global _JR, _ALLS
    os.environ["PRICE_SERIES"] = "spot"; sys.path.insert(0, str(ST)); import traded as T, replay_days as rd, joined_replay as jo; from concurrent.futures import ProcessPoolExecutor; import functools; T.cs.read_rate = functools.lru_cache(None)(T.cs.read_rate)      # each funding file read once: same numbers
    jr, STEPS = T.jr, T.STEPS; J = {j["k"]: j for j in json.loads(JOBS.read_text())}; assert all((OUT / f"{B.name(k)}.csv.gz").exists() for k in J), "not all run"
    H = {int(s): h for s, h in json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"].items()}; W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text()); win = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); jr._dw = win; alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r))
    rd_ = lambda f: pd.read_csv(f, parse_dates=["day"]); fmt = lambda d: d.drop_duplicates(["day", "coin"]).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]].astype(float).fillna(0).sort_index().set_axis(["r", "p", "t"], axis=1)
    def noon(k):
        L = [rd_(OUT / f"{B.name(k)}.csv.gz")]; a, b = Path.home() / "clock_out" / f"{B.name(k + '12')}.csv.gz", ST / "noon" / f"{jo.name(k)}.csv.gz"
        if a.exists(): L.append(rd_(a))
        if b.exists(): L.append(rd_(b))
        L = [d for d in L if len(d)]; return fmt(pd.concat(L)) if L else None
    names = sorted({h for v in H.values() for h in v})
    with ProcessPoolExecutor(4) as ex: MID = {k: fmt(d.reset_index().set_axis(["day", "coin", "ret", "prev_pos", "turn"], axis=1)) for k, d in ex.map(rd.one, names, chunksize=2)}
    NOON = {k: noon(k) for k in J}; JN = {k: fmt(rd_(ST / "joined" / f"{jo.name(k)}.csv.gz")) for k in names if (ST / "joined" / f"{jo.name(k)}.csv.gz").exists()}; every = lambda d: d is None or d.index.get_level_values(0).max() <= pd.Timestamp(END); assert all(map(every, [*NOON.values(), *JN.values()]))
    own = lambda F: {k: T.priced(d) for k, d in F.items() if d is not None}; nn, mm = own(NOON), own({k: MID[k] for k in J}); sh = lambda y: float(y.mean() / y.std() * 365 ** .5) if len(y) > 1 and y.std() > 0 else np.nan
    def passes(k, s, rule):
        if k not in nn: return True
        a = nn[k]; a = a[win.reindex(a.index).to_numpy() <= s]; b = mm[k]; b = b[win.reindex(b.index).to_numpy() <= s]; c = a.index.intersection(b.index)
        if not len(a) or not (a != 0).any(): return True
        return a.mean() > 0 if rule == "A" else sh(a[c]) >= .5 * sh(b[c])
    wmemo = {}; _JR, _ALLS = jr, alls
    def weights(s, ks): q = (s, tuple(ks)); wmemo[q] = wmemo.get(q) or jr.weights(list(ks), None, "erc", frozenset(range(1, s + 1)), alls); return wmemo[q]
    def sums(F):      # each strategy's day, summed over the coins, over the number of coins of the whole book that day: a book is then a weighted sum
        G = {}
        for s, hs in H.items():
            a, z = W[s]["test"]["start"], W[s]["test"]["end"]; D = {k: F[k].loc[a:z] for k in hs if k in F}
            if not D: continue
            n = pd.concat([d.r for d in D.values()]).groupby(level=[0, 1]).size().groupby(level=0).size(); G[s] = pd.DataFrame({k: T.priced(d) * d.r.groupby(level=0).size() for k, d in D.items() if len(d)}).reindex(n.index).fillna(0).div(n, axis=0)
        return G
    S, SJ = sums(MID), sums({k: d for k, d in JN.items()}); SJ = {s: v for s, v in SJ.items() if s >= 18}
    def book(G, keep): return pd.concat([(G[s] * pd.Series(weights(s, keep(s)) if keep(s) else {}, dtype=float).reindex(G[s].columns).fillna(0)).sum(axis=1) for s in G]).sort_index()
    out = {}; kept = {r: {s: [k for k in hs if k not in J or passes(k, s, r)] for s, hs in H.items()} for r in "AB"}; base = book(S, lambda s: H[s]); bj = book(SJ, lambda s: H[s])
    ref = T.priced(rd.load()); c = base.index.intersection(ref.index); out["proof: without the rule, against the replay"] = {"days": [len(base), len(ref)], "largest daily gap": float((base[c] - ref[c]).abs().max())}
    def diff(a, b):
        A = pd.concat([a, b], axis=1).fillna(0).to_numpy(); n = len(A) // 30; Y = A[:n * 30].reshape(n, 30, 2); rng = np.random.default_rng(0); f = lambda y: np.subtract(*(y.mean(0) / y.std(0) * 365 ** .5)); return [round(float(v), 2) for v in np.percentile([f(Y[rng.integers(0, n, n)].reshape(-1, 2)) for _ in range(1000)], [5, 95])]
    yr = lambda d: {int(y): round(sh(v), 2) for y, v in d.groupby(d.index.year)}; out["without the rule"] = {"sharpe": round(sh(base), 2), "by year": yr(base), "from 2022, traded prices": round(sh(bj), 2), "a day at a 20 % fall, %": T.cp.show(base * T.cp.at20(lambda m: base * m))["yearly"]}
    out["without the rule"]["yearly at a 20 % fall"] = out["without the rule"].pop("a day at a 20 % fall, %"); rng = np.random.default_rng(1)
    for r in "AB":
        x, xj = book(S, lambda s: kept[r][s]), book(SJ, lambda s: kept[r][s]); gone = {s: [k for k in H[s] if k not in kept[r][s]] for s in H}; d, dj = sh(x) - sh(base), sh(xj) - sh(bj); C, CJ = [], []
        P = [{s: set(rng.choice([k for k in H[s] if k in J], len(gone[s]), replace=False)) if gone[s] else set() for s in H} for _ in range(200)]; Q = sorted({(s, tuple(k for k in H[s] if k not in pick[s])) for pick in P for s in H} - set(wmemo)); Q = [z for z in Q if z[1]]
        with ProcessPoolExecutor(4) as ex: wmemo.update(zip(Q, ex.map(_w, Q, chunksize=8)))
        for pick in P: q = lambda s: [k for k in H[s] if k not in pick[s]]; C.append(sh(book(S, q)) - sh(base)); CJ.append(sh(book(SJ, q)) - sh(bj))
        out[f"rule {r}"] = {"sharpe": round(sh(x), 2), "by year": yr(x), "from 2022, traded prices": round(sh(xj), 2), "yearly at a 20 % fall": T.cp.show(x * T.cp.at20(lambda m: x * m))["yearly"], "difference": round(d, 2), "5 to 95": diff(x, base), "difference from 2022, traded prices": round(dj, 2), "5 to 95, from 2022": diff(xj, bj), "strategy-windows left out, of the daily ones held": [sum(map(len, gone.values())), sum(k in J for v in H.values() for k in v)], "left out by window": {W[s]["test"]["start"][:7]: len(v) for s, v in gone.items()},
            "as many at random, median and 5 to 95": [round(float(v), 2) for v in np.nanpercentile(C, [50, 5, 95])], "the rule does better than, of 100 random": round(100 * float(np.mean(np.array(C) < d))), "same from 2022, traded prices": round(100 * float(np.mean(np.array(CJ) < dj))),
            "left out most": {k.split("__")[1]: n for k, n in pd.Series([k for v in gone.values() for k in v], dtype=object).value_counts().head(8).items()}, "READING": "WORTH PROPOSING" if d >= .1 and dj >= 0 else "COSTS" if d < -.1 else "CHANGES NOTHING"}
    both = {}
    for k in J:
        if k not in nn: continue
        a, b = nn[k][:"2021-12-31"], mm[k][:"2021-12-31"]; c = a.index.intersection(b.index); m, n = sh(b[c]), sh(a[c]); ws = len(c); both[k.split("__")[1]] = {"days to 2021": ws, "midnight": round(m, 2), "noon": round(n, 2), "leans to 2021": bool(m > 0 and n < .5 * m)}
    later = {k.split("__")[1]: v for k, v in json.loads((B.HERE / "noon_lines.json").read_text())["lines"].items()}
    for i, v in both.items(): z = later.get(i); v["from 2022"] = [z["midnight"], z["noon"], z["weeks"]] if z else None; v["leans from 2022"] = bool(z and z["weeks"] >= 26 and z["midnight"] > 0 and z["noon"] < .5 * z["midnight"]); v["IN BOTH"] = v["leans to 2021"] and v["leans from 2022"]
    out["each strategy, both periods (leans: earns at midnight, noon under half)"] = both; p = [v for v in both.values() if v["from 2022"] and v["from 2022"][2] >= 26]; q1, q2 = (np.mean([v[f] for v in p]) for f in ("leans to 2021", "leans from 2022")); out["in both"] = {"strategies seen in both": len(p), "lean to 2021": sum(v["leans to 2021"] for v in p), "lean from 2022": sum(v["leans from 2022"] for v in p), "in both": sum(v["IN BOTH"] for v in p), "expected if the two had nothing to do with each other": round(len(p) * q1 * q2, 1), "which": [i for i, v in both.items() if v["IN BOTH"]]}
    t = ["# The rule: a daily strategy must also earn at noon (`noon_rule.py`)", "", "| | Without | Rule A: earned at noon | Rule B: noon at least half of midnight |", "|---|---|---|---|"]; keys = ["sharpe", "by year", "from 2022, traded prices", "yearly at a 20 % fall"] + [k for k in out["rule A"] if k not in out["without the rule"]]
    t += [f"| {k} | {out['without the rule'].get(k, '')} | {out['rule A'][k]} | {out['rule B'][k]} |" for k in keys if k not in ("left out by window",)] + ["", f"Both periods: {json.dumps(out['in both'])}", "", "| Strategy | Days to 2021 | Midnight | Noon | From 2022: midnight, noon, weeks | Leans to 2021 | Leans from 2022 | In both |", "|" + "---|" * 8] + [f"| {i} | {v['days to 2021']} | {v['midnight']} | {v['noon']} | {v['from 2022'] or ''} | {'yes' if v['leans to 2021'] else ''} | {'yes' if v['leans from 2022'] else ''} | {'**YES**' if v['IN BOTH'] else ''} |" for i, v in both.items()]
    (B.HERE / "noon_rule.json").write_text(json.dumps(out, indent=1, default=float) + "\n"); (B.HERE / "noon_rule.md").write_text("\n".join(t) + "\n"); print("\n".join(t)); print(out["proof: without the rule, against the replay"])
if __name__ == "__main__": {"jobs": jobs, "run": run, "judge": judge}[sys.argv[1]]()
