"""The 100 drawn plans run on the common coins and windows, three machines, one program (topic 88; asked by the study session, 2026-12-25).
    WHOLE_COPY=<your light copy> VENV_PYTHON -W ignore later/make.py MACHINE [SIDE]        MACHINE: premium, limits or patterns (the column of draw.csv); SIDE: how many at once (3 on 15 GB; not alone: daily windows alone share a folder and are made again)
HOW: orchestration/common_record/helper/common_record.py, unchanged, one plan at a time, in the COPY only (code of commit c9cf5cd059c), PRICE_SERIES=spot. A plan with an older common record in the copy has it removed there first and is made again like the others. The per-window bars and the chart file STAY in the copy.
WRITES, for each plan n: later/made/<n>.days.csv.gz (day, coin, return, position before, traded), <n>.cases.csv.gz (the plan's horizon grid, windows ended by 2021-12-31 ONLY: coin, day, end, forecast, return over the horizon), <n>.json (the plan's answer as our workflow would have given it at the end of 2021, and on all years), and a line in later/made/<MACHINE>.csv: counts and seconds, NO ANSWER. Nothing prints an answer: nobody opens the .json before all 100 are in.
THE ANSWER AT THE END OF 2021: step 5's own code (make_verdict: run_measure, check_result, regime_check, direction_check) with the plan's own measure.py, given only the windows w1 to w18; the direction check on its check windows among those 18, "not judged" if none.
COMPLETE: every coin-window common_record.coin_windows asks is in the chart file; if not, the line says so and the plan is not used until made whole. A plan that fails is said so and NOT replaced.
TOPIC 87: PEPE's and SHIB's close is read from their price file before the traded share and the cases are made. SHIB's data start on 2021-11-30 and PEPE's in 2023: neither is used before 2022 (90-day rule), so no t to the end of 2021 is touched.
RESUMES: a plan with its .json and its line is not run again; commit after each one or at the end.
SECOND DRAW (first ideas, draw2.py): the same program with SAMPLE=2 before it reads draw2.csv and writes made2/.
Why this can't leak: the cases and the answer at the end of 2021 read no window ended later; no window ends after 2026-08-31; the 25 coins are named by common_record_coins()."""
import csv, json, os, re, shutil, subprocess, sys, tempfile, threading, time; from collections import Counter; from pathlib import Path
os.environ["PRICE_SERIES"] = "spot"; [os.environ.setdefault(k, "1") for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")]
HERE = Path(__file__).resolve().parent; COPY = Path(os.environ.get("WHOLE_COPY", "/root/whole_copy2")); S = COPY / "strategy_designer_v2/steps_cards"; PY = sys.executable; NTH = os.environ.get("SAMPLE", ""); MADE = HERE / ("made" + NTH); END = "2021-12-31"; LOCK = threading.Lock()
sys.path[:0] = [str(S / p) for p in ("orchestration/common_record/helper", "05_verification/helper", "common", "../../live_preparation/coin_choice/helper")]
F = "n,bar,run,id,asked,present,left out,seconds,note".split(",")
def early_answer(rec, plan_text, code, W):
    import make_verdict as mv
    from lib import check_windows
    first = [f"w{i}" for i, w in enumerate(W, 1) if w["test"]["end"] <= END]
    try: out = mv.run_measure(PY, rec, code, first); mv.check_result(out)
    except Exception as e: return {"status": "could not run", "why": str(e)[:300]}
    with tempfile.TemporaryDirectory() as t:
        for c in rec.iterdir():
            for w in first:
                if (c / w / "bars.csv.gz").exists(): (Path(t) / c.name / w).mkdir(parents=True); (Path(t) / c.name / w / "bars.csv.gz").symlink_to(c / w / "bars.csv.gz")
        rc = mv.regime_check(Path(t), plan_text)
    out["regime_check"] = rc
    if rc and not rc["passed"]: out["status"] = "mismatch"
    if out["status"] == "confirmed":
        on = [w for w in (check_windows(plan_text, rec)[1] or []) if w in first]; sub = None
        if on:
            try: sub = mv.run_measure(PY, rec, code, on)
            except Exception: pass
        ok, why = mv.direction_check(out, sub) if on else (None, "no check window by the end of 2021"); out["direction_check"] = {"agrees": ok, "why": why}
        if ok is False: out["status"] = "inconclusive"
    out["side"] = mv.idea_direction(plan_text); return out
def one(r):
    import pandas as pd, common_record as c, backtest as bt
    n, run, i = r["n"], r["run"], r["id"]; plan = S / "03_test_plan" / run / "plans" / f"{i}.md"; meas = S / "05_verification" / run / "verdicts" / i / "measure.py"; res = S / "orchestration/common_record" / run / f"{i}.json"; rec = S / "04_backtest" / run / "common/backtests" / i; t0 = time.time()
    res.unlink(missing_ok=True); [shutil.rmtree(S / a / run / "common" / b / i, ignore_errors=True) for a, b in (("05_verification", "verdicts"), ("06_profitability", "checks"), ("04_backtest", "backtests"))]
    p = subprocess.run([PY, str(S / "orchestration/common_record/helper/common_record.py"), str(plan), "--run", run, "--python", PY], cwd=COPY, capture_output=True, text=True); lg = Path("/root/later_logs"); lg.mkdir(exist_ok=True); (lg / f"{n}.log").write_text(p.stdout + p.stderr)
    full = json.loads(res.read_text()); text = plan.read_text(); bar = c.header_fields(text)["data-bar"]; W = json.loads(c.WINDOWS.read_text()); names = c.coins.common_record_coins(); per = c.coin_windows(W, names, c.coins.usable, c.coins.plan_warmup(PY, plan.with_name(i + "_config.json"), bar), None, bar)
    x = pd.read_csv(rec / "chart_bars.csv.gz", low_memory=False); x = x[x.coin.isin([q + "USD" for q in names])]; ask = {(q + "USD", f"w{w}") for q, (keep, _) in per.items() for w in keep}; have = set(zip(x.coin, x.window)); left = Counter(str(why).split(":")[0] for _, l in per.values() for why, ws in l.items() for _ in ws)
    x["at"] = pd.to_datetime(x.timestamp, format="ISO8601", utc=True)
    for q in ("PEPEUSD", "SHIBUSD"):
        k = x.coin == q
        if k.any(): v = pd.read_csv(COPY / f"trading-bot/local_data/kraken_{q}_{bar}.csv", usecols=["timestamp", "close"]); v = v.assign(at=pd.to_datetime(v.timestamp, format="ISO8601", utc=True)).drop_duplicates("at").set_index("at").close; new = x.loc[k, "at"].map(v); gap = (new - x.loc[k, "close"]).abs().max(); assert new.notna().all() and gap <= 1.01e-6, f"{q}: price file does not fit the chart file ({int(new.isna().sum())} bars missing, gap {gap})"; x.loc[k, "close"] = new
    h = int(re.search(r"Horizon: *(\d+)", text[text.index("Criterion:"):] if "Criterion:" in text else text)[1]); end = {f"w{j}": w["test"]["end"] for j, w in enumerate(W, 1)}; X = []
    for (q, w), g in x[x.window.map(end) <= END].groupby(["coin", "window"], sort=False):
        cl = g.close.to_numpy(float); j = list(range(0, len(g) - h, h))
        if j: X.append(pd.DataFrame({"coin": q, "day": g.timestamp.astype(str).str.slice(0, 10).to_numpy()[j], "end": end[w], "f": g.forecast.to_numpy(float)[j], "r": cl[[k + h for k in j]] / cl[j] - 1}))
    z = {"index": False, "float_format": "%.6g", "compression": {"method": "gzip", "mtime": 0}}; MADE.mkdir(exist_ok=True); nn = f"{int(n):03d}"
    (pd.concat(X) if X else pd.DataFrame(columns=["coin", "day", "end", "f", "r"])).to_csv(MADE / f"{nn}.cases.csv.gz", **z)
    with tempfile.TemporaryDirectory() as t: x.drop(columns="at").to_csv(Path(t) / "chart_bars.csv.gz", index=False, compression={"method": "gzip", "compresslevel": 1}); d = bt.book_days(Path(t), names)
    d[["day", "coin", "ret", "prev_pos", "turn"]].to_csv(MADE / f"{nn}.days.csv.gz", **z)
    E = early_answer(rec, text, meas.read_text(), W); (MADE / f"{nn}.json").write_text(json.dumps({"run": run, "id": i, "h": h, "early": E, "all years": {k: full[k] for k in ("step5", "step6")}}, default=float) + "\n")
    line = dict(zip(F, [n, bar, run, i, len(ask), len(ask & have), "; ".join(f"{a} {b}" for a, b in left.items()), round(time.time() - t0), "" if ask <= have else "NOT COMPLETE"])); write(line, r["machine"]); print({k: line[k] for k in ("n", "bar", "asked", "present", "seconds", "note")}, flush=True)
def write(line, machine):
    with LOCK: MADE.mkdir(exist_ok=True); f = (MADE / f"{machine}.csv").open("a", newline=""); w = csv.DictWriter(f, F); f.tell() or w.writeheader(); w.writerow(line); f.close()
def main(machine, side="3"):
    from concurrent.futures import ThreadPoolExecutor
    import pandas, common_record, backtest, make_verdict
    J = [r for r in csv.DictReader((HERE / f"draw{NTH}.csv").open()) if r["machine"] == machine]; out = MADE / f"{machine}.csv"; done = {r["n"] for r in csv.DictReader(out.open()) if r["note"] == ""} if out.exists() else set(); todo = [r for r in J if r["n"] not in done]; print(len(J), "asked,", len(todo), "to make", flush=True)
    def go(r):
        try: one(r)
        except BaseException as e: write(dict(zip(F, [r["n"], r["bar"], r["run"], r["id"], "", "", "", "", "FAILED " + repr(e)[:200]])), machine); print("FAILED", r["n"], repr(e)[:400], flush=True)
    with ThreadPoolExecutor(int(side)) as ex: list(ex.map(go, todo))
    print("END", flush=True)
if __name__ == "__main__": main(*sys.argv[1:])
