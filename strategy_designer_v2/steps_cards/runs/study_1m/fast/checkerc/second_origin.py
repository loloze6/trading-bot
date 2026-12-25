"""Second draw: is each of the 80 truly from a brief? Own reading of the idea files, every name of the same config included.   VENV_PYTHON second_origin.py"""
import csv, json, re, subprocess, hashlib, collections, pathlib
S = pathlib.Path(__file__).resolve().parents[4]; D = pathlib.Path("/root/chk/d2")
I = collections.defaultdict(list); P = {}
for f in subprocess.run(["git", "ls-files", "02_ideation", "07g_patterns", "03_test_plan"], cwd=S, capture_output=True, text=True).stdout.split("\n"):
    p = pathlib.PurePath(f)
    if "ideas" in p.parts and f.endswith(".md"): I[p.stem].append(f)
    if f.endswith("_config.json") and "plans" in p.parts: P[(p.parts[1], p.name[:-12])] = hashlib.md5(json.dumps(json.loads((S / f).read_text()), sort_keys=True).encode()).hexdigest()
same = collections.defaultdict(list)
for k, h in P.items(): same[h].append(k)
def origin(run, i):
    b = i.rsplit("_", 1)[0]; fs = [f for f in I.get(b, []) if f"/{run}/" in f] or I.get(b, [])
    ls = {m.strip() for f in fs for m in re.findall(r"^source.*$", (S / f).read_text(), re.M | re.I)}; br = {m.strip() for f in fs for m in re.findall(r"^brief: *(.*)$", (S / f).read_text(), re.M)}
    return ("child" if re.search(r"\.[a-z]\d", i) else "no file" if not fs else "source" if ls else "brief"), ls, br
def main():
    for t in ("draw2.csv", "draw.csv"):
        N, bad, bs, twins = collections.Counter(), [], [], 0
        for r in csv.DictReader((D / t).open()):
            o = origin(r["run"], r["id"]); N[o[0]] += 1; bs += list(o[2]); tw = [k for k in same[P[(r["run"], r["id"])]] if k != (r["run"], r["id"])]; twins += len(tw)
            for k in [(r["run"], r["id"])] + tw:
                q = origin(*k)
                if q[0] != "brief": bad.append((r["n"], *k, q[0], sorted(q[1])[:2]))
        print(t, dict(N), "other names", twins, "| briefs", len(bs), "different", len(set(bs)))
        if t == "draw2.csv": print("not from a brief, any name:", *bad, sep="\n  ")
if __name__ == "__main__": main()
