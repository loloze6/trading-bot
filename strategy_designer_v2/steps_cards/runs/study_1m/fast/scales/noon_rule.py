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
- Control: as many daily strategies left out at each window, but drawn at random, 200 times: where does the rule stand among them. A rule that does no better than chance selects nothing.
- Expected: A leaves out 1 strategy in 10, changes nothing (within 0.1); B leaves out 1 in 4 and costs a little.
- Caution: every strategy was confirmed at midnight on all years, those after included; so the book without the rule is flattered, and a rule that removes some of the luck can look like a cost. Read with that in mind.
Why this can't leak: at window k+1 the rule reads windows 1 to k; a noon day is used from its close; no price after 2026-08-31 is in the folder (asserted)."""
import gzip, json, os, shutil, subprocess, sys, time, warnings; warnings.filterwarnings("ignore")
os.environ.setdefault("STUDY_CACHE", os.path.expanduser("~/study_cache"))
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
if __name__ == "__main__": {"jobs": jobs, "run": run}[sys.argv[1]]()
