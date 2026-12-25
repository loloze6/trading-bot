"""The missing coin-windows of v8's and v28's strategies.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/two/run.py prices | main | twelve | mend   -> /root/two/days/<strategy>.<22|25>.<main|twelve>.csv.gz
later/choice/run.py's set-up (moving/bot_moving.py's own code). Order: weight for the time taken. Resumable; never two at once.
Why this can't leak: finished plans, each coin alone; no price after 2024-12-31 (22) or 2026-08-31 (25), asserted there."""
import json, shutil, subprocess, sys, time; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
H = Path(__file__).resolve().parent; what = sys.argv[1]; O = Path("/root/two"); (O / "days").mkdir(parents=True, exist_ok=True); C = Path("/root/choice"); LINK = Path("/root/replica/trading-bot/local_data")
def module(per):
    p = H.parent / "choice/run.py"; g = {"__file__": str(p), "__name__": "choice_run"}; old = sys.argv; sys.argv = ["run.py", "none", per]; exec(compile(p.read_text().rsplit("\n{", 1)[0], str(p), "exec"), g); sys.argv = old; return g["m"]
def prices():
    import yaml; m = module("22"); x = O / "extra22"; x.mkdir(exist_ok=True); m.B.DATA = x; m.LAST = x / "last_day.json"; m.lists = lambda: {"a": {"2024-10-01": ["AUCTION", "DENT", "LSK"]}, "b": {}}; keep = C / "22/prices.json"; m.data()
    for per, src in (("22", [C / "22/prices", C / "22L/prices", x]), ("25", [C / "25/prices", C / "25L/prices"])):
        d = O / per; d.mkdir(exist_ok=True); cov = {}
        for s in src:
            cov |= {k: v for k, v in yaml.safe_load((s / "coverage.yaml").read_text())["files"].items() if k not in cov}
            for f in s.glob("kraken_*.csv"):
                t = d / f.name
                if not t.exists(): shutil.copy(f, t)
                elif f.stat().st_size != t.stat().st_size: print("differs", s.parent.name, f.name)
        (d / "coverage.yaml").write_text(yaml.safe_dump({"files": cov})); print(per, len(list(d.glob("*_1h.csv"))), "coins")
def run(kind):
    todo = json.loads((O / ("mend.json" if kind == "mend" else "todo12.json" if kind == "twelve" else "todo.json")).read_text()); jobs = []; speed = {"1d": 70, "4h": 60, "1h": 25}; tot = {p: sum(s["weight"].get(p, 0) for s in todo) for p in ("v8", "v28")}
    for s in todo:
        w = {}
        for g in (("alike", "ours") if kind == "main" else ("mend",) if kind == "mend" else ("alike 12",)):
            for c, v in s["want"][g].items(): w.setdefault(c, []).extend(v)
        n = sum(map(len, w.values())); worth = sum(s["weight"].get(p, 0) / tot[p] for p in tot); jobs.append((worth / max(n / speed[s["bar"]], .5), n, s, w))
    M = {}; t0 = time.time(); jobs.sort(key=lambda j: -j[0]); print(len(jobs), "strategies,", sum(j[1] for j in jobs), "coin-windows", flush=True)
    with ThreadPoolExecutor(4) as pool:
        for i, (_, n, s, w) in enumerate(jobs, 1):
            for per, lo, hi in (("22", 19, 27), ("25", 28, 32)):
                a = {c: sorted(x for x in v if lo <= x <= hi) for c, v in w.items()}; a = {c: v for c, v in a.items() if v}
                if per not in M: M[per] = module(per)
                m = M[per]; f = O / "days" / f"{m.name(s['k'])}.{per}.{kind}.csv.gz"
                if f.exists() or not a: continue
                LINK.unlink(); LINK.symlink_to(O / per); cr, bt = m.B.engine(); WI = json.loads(cr.WINDOWS.read_text()); tmp = O / "tmp"; tmp.mkdir(exist_ok=True)
                try: k, asked, bad, left, sec = m.one({"k": s["k"], "plan": str(m.B.RS / s["plan"]), "bar": s["bar"], "coins": {}}, cr, bt, pool, WI, a, tmp); (tmp / f"{m.name(s['k'])}.csv.gz").replace(f); print(i, len(jobs), per, s["bar"], s["k"][:55], f"{k} of {asked} coin-windows, {sec:.0f} s, failed {len(bad)}", bad[:1], "left out", left, f"| {(time.time() - t0) / 60:.0f} min", flush=True)
                except Exception as e: print(i, "FAILED", per, s["k"][:60], type(e).__name__, str(e)[:300], flush=True)
    print("END", kind, flush=True)
{"prices": prices, "main": lambda: run("main"), "twelve": lambda: run("twelve"), "mend": lambda: run("mend")}[what]()
