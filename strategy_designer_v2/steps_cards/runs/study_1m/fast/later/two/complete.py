"""Is every strategy there on every coin and window it is asked for, or is there a stated reason?   VENV_PYTHON -W ignore later/two/complete.py two | twelve | more | choice | long   (stops with an error if not)   -> tables/complete_<which>.json
Asked for: the coins of the matches or lists, in the windows of their quarters. A reason is one the engine's own rule gives (common_record.coin_windows: the coin's first 90 days, a history shorter than the plan's, a hole in the prices), computed again here from the price files, not read in a log or a job list.
Added on 2026-12-25 after 1,058 coin-windows of 2025-26 were found never run (RUN.md).
Why this can't leak: counts files and dates only; no price change, no gain."""
import hashlib, json, sys; from collections import Counter; from pathlib import Path; import pandas as pd
H = Path(__file__).resolve().parent; C = Path("/root/choice"); O = Path("/root/two"); TB = Path("/root/replica/trading-bot"); nm = lambda k: hashlib.md5(k.encode()).hexdigest()[:12]
W = json.loads(Path("/root/replica/strategy_designer_v2/steps_cards/04_backtest/windows/research_2016.json").read_text()); RS = Path("/root/replica/strategy_designer_v2/steps_cards")
def quarters(w, Q): t = W[w - 1]["test"]; return [q for q in Q if q <= t["end"] and str((pd.Timestamp(q) + pd.DateOffset(months=3)).date()) > t["start"]]
def rows(files):
    out = set()
    for f in files:
        if f.exists(): d = pd.read_csv(f, usecols=["coin", "window"]).drop_duplicates(); out |= {(c.removesuffix("USD"), int(str(w).lstrip("w"))) for c, w in zip(d.coin.astype(str), d.window)}
    return out
def folders(k, kinds): n = nm(k) + ".csv.gz"; return [f for per, old in (("22", "/root/moving"), ("25", "/root/more")) for f in (Path(old, "days", n), *(C / per / f"days_{x}" / n for x in kinds), *([C / (per + "L") / "days_long" / n, O / "days" / f"{nm(k)}.{per}.main.csv.gz", O / "days" / f"{nm(k)}.{per}.mend.csv.gz", O / "days" / f"{nm(k)}.{per}.twelve.csv.gz"] if "two" in kinds else [C / (per + "L") / "days_long" / n] if "long" in kinds else []))]
def check(asked, prices, which):
    """asked: {key: (plan, bar, {(coin, window)}, kinds)}"""
    sys.path.insert(0, str(H)); g = {"__file__": str(H / "run.py"), "__name__": "two_run"}; old = sys.argv; sys.argv = ["run.py", "none"]; exec((H / "run.py").read_text().rsplit("\n{", 1)[0], g); sys.argv = old; cr, _ = g["module"]("22").B.engine(); co = cr.coins; hole, why, cache, n = [], Counter(), {}, 0
    for k, (plan, bar, ask, kinds) in asked.items():
        miss = ask - rows(folders(k, kinds)); n += len(ask); warm = co.plan_warmup(sys.executable, Path(plan).with_name(Path(plan).stem + "_config.json"), bar) if miss else None
        for c, w in sorted(miss):
            f = prices["22" if w < 28 else "25"]; i = (c, bar, warm, str(f))
            if i not in cache:
                try: cache[i] = {x: r.split(":")[0] for r, xs in cr.coin_windows(W, [c], lambda a, s, d=f: co.usable(a, s, None, d), warm, f, bar)[c][1].items() for x in xs}
                except Exception as e: cache[i] = {"error": f"{type(e).__name__} {str(e)[:80]}"}
            r = cache[i].get(w); why[r or "NO REASON"] += 1
            if r is None: hole.append((nm(k), bar, c, w, cache[i].get("error", "")))
    out = {"coin-windows asked for": n, "without a row": sum(why.values()), "reasons": dict(why), "holes by strategy": dict(Counter(f"{a} {b}" for a, b, *_ in hole)), "holes": hole[:60]}; "list" in sys.argv and Path(f"/root/two/holes_{which}.json").write_text(json.dumps(hole)); (H / f"tables/complete_{which}.json").write_text(json.dumps(out, indent=1) + "\n"); print(which, {a: b for a, b in out.items() if a != "holes"}, hole[:6], flush=True); return hole
def two(year=False):
    J = json.loads((H / "tables/match.json").read_text()); M = J["match 12 months" if year else "match"]; ask = {(c, w) for w in range(19, 33) for q in quarters(w, M) for b, al in M[q].items() for c in (b, *al)}
    return check({s["k"]: (RS / s["plan"], s["bar"], ask, ("match", "rest", "two")) for s in json.loads((O / "todo.json").read_text())}, {"22": O / "22", "25": O / "25"}, "twelve" if year else "two")
def old(which):
    A = {}; M = json.loads((H.parent / "choice/tables/match.json").read_text())
    for per, f in (("22", "/root/moving"), ("25", "/root/more")):
        if which == "more" and per == "22": continue
        for j in json.loads(Path(f, "jobs.json").read_text()):
            if j["bar"] != "1d": continue
            a = {(c, w) for c, v in j["coins"].items() for w in v}; ws = {w for _, w in a}
            if which == "choice": a = {(c, w) for w in ws for q in quarters(w, M["match"]) for c in ({x for b, al in M["match"][q].items() for x in (b, *al)} | set(M["rule 60"][q]))}
            if which == "long": L = json.loads((H.parent / "choice/tables/match_long.json").read_text()); a = {(c, w) for w in ws for q in quarters(w, M["match"]) for m in (M["match"], L["12"], L["24"]) for b, al in m[q].items() for c in (b, *al)}
            p = A.setdefault(j["k"], (j["plan"], "1d", set(), ("match", "rest") if which == "choice" else ("match", "rest", "long") if which == "long" else ())); p[2].update(a)
    return check(A, {"22": C / "22/prices", "25": C / "25/prices"} if which == "choice" else {"22": O / "22", "25": O / "25"} if which == "long" else {"22": TB / "local_data_to_2024", "25": TB / "local_data_2025"}, which)
if __name__ == "__main__": h = two(sys.argv[1] == "twelve") if sys.argv[1] in ("two", "twelve") else old(sys.argv[1]); assert not h, f"{len(h)} coin-windows without a row and without a reason"
