"""The sample NOT kept by its answer: which 100 plans. (topic 88; asked by the study session, 2026-12-25)   VENV_PYTHON later/draw.py   -> later/draw.csv
RULE, committed before it is run. From every plan ever judged by step 5 (plans.py's list: 2,125, each criterion once): (1) books already among the 291 common records are out (same config); (2) one name a book: one drawn at random among the names of the same config; (3) 100 drawn at random, seed 2588, no quota: daily, 4-hour and hourly come in their natural share; confirmed and refused as they come. No answer is read by the rule; the list does not show it.
A plan that cannot be run (no measure.py, a component's data missing) stays in the list, is said so, and is NOT replaced.
MACHINES (the last 15 lines of premium were given to checker C while running, 2026-12-25; the draw is unchanged): premium 34, limits 33, patterns 33, balanced by hours: hourly 0.33 h, 4-hour 0.2, daily 0.08 (measured today, side by side in a light copy).
Why this can't leak: the draw reads names, bars and configs, no result."""
import csv, hashlib, json, re; from pathlib import Path
import numpy as np
L = Path(__file__).resolve().parent; S = L.parents[4]
def canon(x): return {k: canon(v) for k, v in sorted(x.items()) if k not in ("id", "name", "label")} if isinstance(x, dict) else [canon(v) for v in x] if isinstance(x, list) else x
hsh = lambda p: hashlib.sha1(json.dumps(canon(json.loads(p.read_text()))).encode()).hexdigest()[:12]
def main():
    REG = json.loads((S / "orchestration/ideas_similarities_check/register/books.json").read_text()); common = set()
    for b in REG:
        j = S / "orchestration/common_record" / b["run"] / f"{b['id']}.json"
        if j.exists(): p = S / json.loads(j.read_text())["plan"]; common.add(hsh(p.with_name(p.stem + "_config.json")))
    B, n, seen = {}, 0, set()
    for p in sorted(S.glob("05_verification/*/verdicts/*/result.json")):
        run, i = p.parts[-4], p.parts[-2]; pl = S / "03_test_plan" / run / "plans" / f"{i}.md"; cf = pl.with_name(i + "_config.json")
        if not (pl.exists() and cf.exists()): continue
        t = pl.read_text(); g = lambda k: (re.search(rf"^{k}: (.*)$", t, re.M) or [None, ""])[1]; co = ", ".join(sorted(g("data-instruments").split(", "))); assert not {"ICP", "CVX", "QNT", "MANA"} & set(co.split(", ")); h = hsh(cf); key = (h, co, g("data-period"), t[t.index("Criterion:"):] if "Criterion:" in t else "")
        if key in seen: continue
        seen.add(key); n += 1; B.setdefault(h, []).append({"run": run, "id": i, "bar": g("data-bar"), "measure.py": (p.parent / "measure.py").exists()})
    left = sorted(h for h in B if h not in common); r = np.random.default_rng(2588); pick = [dict(B[h][int(r.integers(len(B[h])))], book=h) for h in (left[i] for i in r.choice(len(left), 100, replace=False))]; H = {"1h": .33, "4h": .2, "1d": .08}; room, load = {"premium": 34, "limits": 33, "patterns": 33}, {"premium": 0., "limits": 0., "patterns": 0.}
    for x in sorted(pick, key=lambda x: -H.get(x["bar"], .33)): m = min((q for q in room if room[q]), key=lambda q: load[q]); x["machine"] = m; room[m] -= 1; load[m] += H.get(x["bar"], .33)
    with (L / "draw.csv").open("w", newline="") as f: w = csv.DictWriter(f, ["n", "machine", "bar", "run", "id", "book", "measure.py"]); w.writeheader(); [w.writerow({"n": k + 1, **x}) for k, x in enumerate(pick)]
    from collections import Counter; print(n, "plans;", len(B), "books;", len(left), "not among the common records; drawn", Counter(x["bar"] for x in pick), "| no measure.py:", sum(not x["measure.py"] for x in pick), "| hours", {k: round(v, 1) for k, v in load.items()})
if __name__ == "__main__": main()
