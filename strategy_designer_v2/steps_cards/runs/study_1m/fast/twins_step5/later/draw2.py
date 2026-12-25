"""THE SECOND DRAW: 80 ideas FROM A BRIEF, one a brief. (asked by the study session, 2026-12-25; definition agreed before the seed)   VENV_PYTHON later/draw2.py   -> later/draw2.csv
WHY: checker C's lead says the t carries a link on first ideas and none on grown ones; the free check (first.py) showed that "first" must be read from the idea file's `source:` line, not the id.
RULE, committed before it is run. The books judged by step 5, as draw.py lists them (same config = one book). Out: those with a common record; the 100 of draw.csv; those with any name that is a pattern or a child (first.py's kinds()). Left: books all of whose names come from a brief. (1) 80 briefs drawn at random among theirs (a brief = its full name on the idea's `brief:` line, a number being used twice), seed 25812; (2) in each, one book at random; (3) one name of it at random. No quota of bars. No answer is read by the rule. A plan that fails is said so and NOT replaced.
MACHINES: premium, limits, patterns, checkerc, 20 each, balanced by hours.
Why this can't leak: the draw reads names, briefs, bars and configs, no result."""
import csv, json; from collections import Counter
import numpy as np
from draw import S, L, hsh
from first import kinds
import re; from pathlib import Path; import subprocess
def briefs(keys):
    I = {}
    for f in subprocess.run(["git", "ls-files", "02_ideation"], cwd=S, capture_output=True, text=True).stdout.split("\n"):
        if "/ideas/" in f and f.endswith(".md"): p = Path(f); I.setdefault(p.stem, []).append(p)
    def one(k): run, i = k.split("__", 1); i = i.rsplit("_", 1)[0]; c = [p for p in I.get(i, []) if run in p.parts] or I.get(i, []); m = c and re.search(r"^brief: *(.*)$", (S / c[0]).read_text(), re.M); return m[1].strip() if m else None
    return [one(k) for k in keys]
def main():
    REG = json.loads((S / "orchestration/ideas_similarities_check/register/books.json").read_text()); out = {r["book"] for r in csv.DictReader((L / "draw.csv").open())}
    for b in REG:
        j = S / "orchestration/common_record" / b["run"] / f"{b['id']}.json"
        if j.exists(): p = S / json.loads(j.read_text())["plan"]; out.add(hsh(p.with_name(p.stem + "_config.json")))
    B = {}
    for p in sorted(S.glob("05_verification/*/verdicts/*/result.json")):
        run, i = p.parts[-4], p.parts[-2]; pl = S / "03_test_plan" / run / "plans" / f"{i}.md"; cf = pl.with_name(i + "_config.json")
        if not (pl.exists() and cf.exists()): continue
        co = (re.search(r"^data-instruments: (.*)$", pl.read_text(), re.M) or ["", ""])[1].split(", "); assert not {"ICP", "CVX", "QNT", "MANA"} & set(co); B.setdefault(hsh(cf), []).append({"run": run, "id": i, "bar": i.rsplit("_", 1)[1], "measure.py": (p.parent / "measure.py").exists()})
    names = sorted({f"{v['run']}__{v['id']}" for b in B.values() for v in b}); K, F = dict(zip(names, kinds(names))), dict(zip(names, briefs(names))); by = {}
    for h in sorted(B):
        q = [f"{v['run']}__{v['id']}" for v in B[h]]
        if h not in out and all(K[k] == "brief" for k in q) and F[q[0]]: by.setdefault(F[q[0]], []).append(h)
    r = np.random.default_rng(25812); bs = sorted(by); pick = []
    for i in r.choice(len(bs), 80, replace=False): h = by[bs[i]][int(r.integers(len(by[bs[i]])))]; pick.append(dict(B[h][int(r.integers(len(B[h])))], book=h, brief=bs[i]))
    H = {"1h": .33, "4h": .2, "1d": .08}; M = ("premium", "limits", "patterns", "checkerc"); room, load = dict.fromkeys(M, 20), dict.fromkeys(M, 0.)
    for x in sorted(pick, key=lambda x: -H.get(x["bar"], .33)): m = min((q for q in M if room[q]), key=lambda q: load[q]); x["machine"] = m; room[m] -= 1; load[m] += H.get(x["bar"], .33)
    with (L / "draw2.csv").open("w", newline="") as f: w = csv.DictWriter(f, ["n", "machine", "bar", "run", "id", "book", "brief", "measure.py"]); w.writeheader(); [w.writerow({"n": k + 1, **x}) for k, x in enumerate(pick)]
    print(sum(map(len, by.values())), "books of", len(bs), "briefs; drawn", len(pick), Counter(x["bar"] for x in pick), "| no measure.py:", sum(not x["measure.py"] for x in pick), "| hours", {k: round(v, 1) for k, v in load.items()})
if __name__ == "__main__": main()
