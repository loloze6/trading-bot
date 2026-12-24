"""The coin-windows RUN.md needs and that moving/ and later/more/ have not run.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/choice/run.py data|same|match|rest|long 22|25|22L|25L   -> /root/choice/<22|25>/days*/
moving/bot_moving.py's own code (22) or later/more/run_2025.py's (25); only folders and coin names differ. Each period has its own price folder; the engine's local_data is a link to it. Resumable; never two at once.
Why this can't leak: as those two scripts (no price after 2024-12-31, or 2026-08-31, asserted there); names from match.json, made from the quarter before."""
import json, os, sys, time, types
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
H = Path(__file__).resolve().parent; FA = H.parents[1]; what, per = sys.argv[1:3]; LONG = per.endswith("L"); per = per[:2]; sys.path[:0] = [str(H.parent / "more")]; import run_2025 as R25
D = Path("/root/choice") / sys.argv[2]; D.mkdir(parents=True, exist_ok=True); MA = json.loads((H / "tables/match.json").read_text())
if per == "25": m = R25.m
else: m = types.ModuleType("moving_22"); m.__file__ = str(FA / "moving/bot_moving.py"); sys.modules["moving_22"] = m; s = Path(m.__file__).read_text(); a = '(HERE / "tables/prices.json").write_text'; assert s.count(a) == 1; exec(compile(s.replace(a, f'Path("{D}/prices.json").write_text').split('if __name__ == "__main__"')[0], m.__file__, "exec"), m.__dict__)
OLD = m.OUT; J = [j for j in json.loads(m.JOBS.read_text()) if j["bar"] == "1d"]; LINK = m.B.DATA; W = json.loads((m.B.RS / "04_backtest/windows/research_2016.json").read_text()); L0 = m.lists(); ML = json.loads((H / "tables/match_long.json").read_text()) if LONG else None; QQ = [q for q in MA["match"] if (q < "2025") == (per == "22")]
def coins(q, k): return {c for n in ("12", "24") for v in ML[n][q].values() for c in v} if k == "long" else {c for v in MA["match"][q].values() for c in v} if k == "match" else set(MA["rule 60"][q])
def want(j, k):
    out = {}
    for w in sorted({w for v in j["coins"].values() for w in v}):
        t = W[w - 1]["test"]; qs = [q for q in QQ if q <= t["end"] and str((pd.Timestamp(q) + pd.DateOffset(months=3)).date()) > t["start"]]; have = {c for c, v in j["coins"].items() if w in v}; s = {c for q in qs for c in coins(q, "match")} - have
        if k == "rest": s = {c for q in qs for c in coins(q, "rest")} - have - s
        if k == "long": s = {c for q in qs for c in coins(q, "long")} - have - s - {c for q in qs for c in coins(q, "rest")}
        for c in sorted(s): out.setdefault(c, []).append(w)
    return out
def link(): folder = D / "prices"; folder.mkdir(exist_ok=True); LINK.is_symlink() and LINK.unlink(); (not LINK.exists()) or LINK.rename(LINK.with_name("local_data_2025")); LINK.symlink_to(folder)
def data():
    folder = D / "prices"; folder.mkdir(exist_ok=True); m.B.DATA = folder; m.LAST = D / "last_day.json"; m.HERE = D if per == "25" else m.HERE; m.lists = lambda: {"a": L0["a"], "b": {q: sorted((coins(q, "long") if LONG else coins(q, "match") | coins(q, "rest")) | set(L0["b"].get(q, []))) for q in QQ}}
    P = H.parent / "more/tables/prices_2025.json"; keep = P.read_bytes(); m.data(); (D / "prices.json").write_bytes(P.read_bytes() if per == "25" else (D / "prices.json").read_bytes()); P.write_bytes(keep); R25.m.B.DATA = folder; R25.anew()
def run(k, only=None, limit=None):
    link(); cr, bt = m.B.engine(); out = D / ("days_" + k); out.mkdir(exist_ok=True); t0 = time.time(); todo = [(j, only or want(j, k)) for j in J if not (out / f"{m.name(j['k'])}.csv.gz").exists()][:limit]; print(len(todo), "to run,", sum(len(w) for _, a in todo for w in a.values()), "coin-windows", flush=True)
    with ThreadPoolExecutor(4) as pool:
        for i, (j, a) in enumerate(todo, 1):
            if not a: continue
            if only: ws = {w for v in j["coins"].values() for w in v}; a = {c: [w for w in v if w in ws and w in j["coins"].get(c, [])] for c, v in only.items()}
            try: n, asked, bad, left, s = m.one(j, cr, bt, pool, W, a, out); print(i, len(todo), j["k"][:50], f"{n} of {asked} coin-windows, {s:.0f} s, failed {len(bad)}", bad[:1], "left out", left, f"| {(time.time() - t0) / 60:.0f} min", flush=True)
            except Exception as e: print(i, "FAILED", j["k"][:60], type(e).__name__, str(e)[:300], flush=True)
def same():
    """Coins of ours and others already run, again in the new folder: the same days?"""
    w = list(range(19, 28)) if per == "22" else list(range(28, 33)); run("same", {c: w for c in ("LTC", "ZEC", "SOL")}, 3); worst, n = 0., 0
    for f in (D / "days_same").glob("*.csv.gz"): a, b = (pd.read_csv(p).set_index(["window", "coin", "day"])[["ret", "prev_pos", "turn"]].fillna(0) for p in (f, OLD / f.name)); b = b.loc[b.index.isin(a.index)]; assert len(a) == len(b); worst, n = max(worst, float((a - b.reindex(a.index)).abs().max().max())), n + len(a)
    print("SAME?", n, "coin-days, largest difference", worst); assert n and worst < 1e-6
{"data": data, "same": same, "match": lambda: run("match"), "rest": lambda: run("rest"), "long": lambda: run("long")}[what]()
