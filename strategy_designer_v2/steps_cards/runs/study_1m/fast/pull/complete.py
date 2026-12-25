"""Is every strategy there on every coin and window it is asked for, or is there a stated reason?   VENV_PYTHON -W ignore pull/complete.py   (stops with an error if not)   -> pull/tables/complete.json
The check of later/two/complete.py (same idea, own files). Asked for: (a) joined runs: each strategy either rule holds from 2022 on, its 25 coins, the windows it is held in; (b) common records: each book let in by today's rule at any date, 25 coins, every window from 1 to 32 it is read in.
A reason is one the engine's own rule gives (common_record.coin_windows: first 90 days, history shorter than the plan's, a hole in the prices), computed again here from the price files. Why this can't leak: counts files and dates only."""
import json, os, sys, warnings; warnings.filterwarnings("ignore"); os.environ["PRICE_SERIES"] = sys.argv[1] if len(sys.argv) > 1 else "joined"
from collections import Counter; from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parents[1]), str(HERE.parent)]; os.environ.setdefault("STUDY_CACHE", "/root/study_cache")
import joined_replay as jo; cr, cn, W = jo.cr, jo.cn, jo.W; ROWS = {r["key"]: r for r in json.loads((jo.STEPS / "register/books.json").read_text())} if (jo.STEPS / "register/books.json").exists() else __import__("replay_days").jr.ROWS
def plan(r): p = cr.find_plan(r["run"], r["id"])[0]; bar = cr.header_fields(p.read_text())["data-bar"]; return p.with_name(p.stem + "_config.json"), bar
def reasons(r, coins): cfg, bar = plan(r); return cr.coin_windows(W, coins, cr.coins.usable, cr.coins.plan_warmup(sys.executable, cfg, bar), None, bar)
def main():
    R = pd.read_pickle("/root/pull/who.pkl"); kind = os.environ["PRICE_SERIES"]; coins = cn.common_record_coins(); ask = {}
    for k, v in R.items():
        if kind == "joined" and k >= 18:
            for l in ("today", "pull"):
                for x in v[l]["held"]: ask.setdefault(x, set()).add(k + 1)
        if kind == "spot":
            for x in v["today"]["in"] + v["pull"]["in"]: ask.setdefault(x, set()).add(k + 1)
    why, hole, n = Counter(), [], 0
    for x, ws in ask.items():
        r = ROWS[x]
        if kind == "joined": f = jo.OUT / f"{jo.name(x)}.csv.gz"; f = f if f.exists() else Path("/root/pull/joined") / f.name; d = pd.read_csv(f, usecols=["day", "coin"], parse_dates=["day"]) if f.exists() else pd.DataFrame({"day": pd.to_datetime([]), "coin": []})
        else: d = pd.read_pickle(Path("/root/pull/days") / f"{jo.name(x)}.pkl").reset_index()[["day", "coin"]]
        w = pd.Series({q: i + 1 for i, y in enumerate(W) for q in pd.date_range(y["test"]["start"], y["test"]["end"])}); have = set(zip(d.coin.str.removesuffix("USD"), d.day.map(w))); want = {(c, i) for c in coins for i in ws}; miss = want - have; n += len(want)
        if not miss: continue
        z = reasons(r, coins)
        for c, i in miss:
            q = next((str(t).split(":")[0] for t, l in z[c][1].items() if i in l), None); why[q or "NO REASON"] += 1
            if q is None: hole.append((jo.name(x), r["bar"], c, i))
    o = {"strategies": len(ask), "coin-windows asked for": n, "without a row": sum(why.values()), "reasons": dict(why), "holes": hole[:60], "number of holes": len(hole)}; p = HERE / "tables/complete.json"; J = json.loads(p.read_text()) if p.exists() else {}; J[kind] = o; p.write_text(json.dumps(J, indent=1) + "\n"); print(kind, {a: b for a, b in o.items() if a != "holes"}, hole[:6]); assert not hole, f"{len(hole)} coin-windows without a row and without a reason"
if __name__ == "__main__": main()
