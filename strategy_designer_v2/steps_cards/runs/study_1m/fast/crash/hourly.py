"""Direction 30: fills the hole left by the records (the hourly strategies' orders of 9 coins). Reruns the hourly strategies the replay held, their plans unchanged, by ../joined_replay.py's own function, on the prices the bot trades, those 9 coins only, only the windows that hold one of the 18 hours; keeps their bars. (All coins would take about 7 hours: started, stopped.)
  PRICE_SERIES=joined STUDY_CACHE=/root/cache/crash VENV_PYTHON crash/hourly.py run [WORKERS]   resumes -> STUDY_CACHE/raw/<name>/chart_bars.csv.gz       ... check: against ../joined/<name>.csv.gz (committed: the share traded a day)
Why this can't leak: finished plans on past windows; no gain is read here or shown (the check compares trades only)."""
import os, sys, time
os.environ["PRICE_SERIES"] = "joined"; os.environ.setdefault("STUDY_CACHE", "/root/cache/crash")
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1])); import joined_replay as J
days = {pd.Timestamp(x["hour"]).normalize() for x in json.loads((HERE / "hours.json").read_text())}; NEED = [i + 1 for i, w in enumerate(J.W) if any(pd.Timestamp(w["test"]["start"]) <= d <= pd.Timestamp(w["test"]["end"]) for d in days)]
MISS = "ALGO ATOM BCH CRV DOT FIL GRT LDO PEPE".split()
def jobs(): return [(k, [w for w in ws if w in NEED], r) for k, ws, r in J.jobs() if r["bar"] == "1h" and any(w in NEED for w in ws)]
def do(j):
    f = J.RAW / J.name(j[0]) / "chart_bars.csv.gz"; done = f.parent / "done"
    if done.exists(): return "there already"
    try: d, s, bad = J.one(j, MISS, "keep"); done.write_text(json.dumps({"windows": j[1], "not run": bad})); return f"{len(d)} coin-days, {s:.0f} s, not run {len(bad)}"
    except Exception as e: return f"FAILED {type(e).__name__}: {str(e)[:200]}"
if __name__ == "__main__":
    L = jobs(); print("windows", NEED, "|", len(L), "strategies,", sum(len(w) for _, w, _ in L), "strategy-windows", flush=True)
    if sys.argv[1] == "run":
        t = time.time()
        with ThreadPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as ex:
            for j, r in zip(L, ex.map(do, L)): print(j[2]["bar"], j[0][:60], j[1], r, f"{(time.time() - t) / 60:.1f} min", flush=True)
    else:
        for k, ws, r in L:
            d = J.bt.book_days(J.RAW / J.name(k), MISS).set_index(["day", "coin"]); c = pd.read_csv(J.OUT / f"{J.name(k)}.csv.gz", parse_dates=["day"]).set_index(["day", "coin"]); m = d.join(c, rsuffix="_c", how="left"); print(r["bar"], k[:50], "coin-days", len(m), "in the committed file", int(m.turn_c.notna().sum()), "| largest difference: share traded", float((m.turn - m.turn_c).abs().max()), "position", float((m.prev_pos - m.prev_pos_c).abs().max()))
