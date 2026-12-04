"""B28: each brief's and each recent idea's main claim beside the regime it names and the side it bets.

  python3 runs/night_readings_a25_b28/b28_claims.py      writes runs/night_readings_a25_b28/b28_claims.csv

One row per file: the briefs (01_brief/briefs/*.md and the briefs of the last 3 days' runs), the ideas of the last 3
days (the runs of b28_census.py). The claim: an idea's "Idea:" sentence, a brief's first sentence after its header.
The regime's trend word: the idea's `regime:` line, else the first "rising/falling/choppy" of the claim. The side: the
`side:` line (an idea's; a brief's "short only" read as short). `with_the_name`: the claim says the price goes on in
the direction the trend's name says (falling: falls / keeps falling / decline carries on; rising: rises / keeps rising /
rally continues), by the word lists below; `conditional`: the claim conditions it on a recent move or another signal
("a coin that has fallen over three days ..."), as against the regime alone. Hand-checked in the run's reading.
"""
import csv, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
import importlib.util
spec = importlib.util.spec_from_file_location("census", HERE / "b28_census.py"); census = importlib.util.module_from_spec(spec)
spec.loader.exec_module(census)

DOWN = re.compile(r"\b(keeps? falling|keeps? sliding|keeps? dropping|falls? further|further (fall|decline|drop|losses)|"
                  r"(fall|decline|slide|drop|downtrend|selling)s? (carries|carry|continues?|persists?|extends?|goes on|builds?)|"
                  r"continues? (to fall|down|lower|falling|sliding|its fall|its decline)|carr(y|ies) on (falling|down|lower)|"
                  r"(more|deeper|larger) (fall|decline|drop)s? (over|in) the (next|following))", re.I)
UP = re.compile(r"\b(keeps? rising|keeps? climbing|keeps? going up|rises? further|further (rise|gain|rally)|"
                r"(rise|rally|uptrend|gain|push|burst|advance)s? (carries|carry|continues?|persists?|extends?|goes on|builds?)|"
                r"continues? (to rise|up|higher|rising|climbing|its rise)|carr(y|ies) on (rising|up|higher))", re.I)
CONDITION = re.compile(r"\b(that has|which has|after|when|whose|the more|the further|the larger|the deeper|a coin's move|"
                       r"(a|the) (day|week|stretch|run|move|fall|rise|drop|rally|break|close|burst)\b)", re.I)


def claim(text):
    body = re.sub(r"^\s*---\n.*?---\n", "", text, flags=re.S)
    body = re.sub(r"^\s*---\n", "", body)
    m = re.search(r"Idea:\s*(.+?)(?:\n|$)", body)
    s = m.group(1) if m else next((l for l in body.splitlines() if l.strip()), "")
    return re.split(r"(?<=[.!?])\s", s.strip())[0]


def main():
    rows = []
    for kind, f in census.files():
        if kind == "prompt":
            continue
        t = f.read_text(errors="ignore")
        hdr = dict(re.findall(r"^(regime|side):\s*(.+)$", t, re.M))
        c = claim(t)
        tw = re.search(r"\b(rising|falling|choppy)\b", (hdr.get("regime") or "") + " " + c, re.I)
        trend = tw.group(1).lower() if tw else ""
        side = (hdr.get("side") or "").split()[0].lower() if hdr.get("side") else ""
        down, up = bool(DOWN.search(c)), bool(UP.search(c))
        with_name = (trend == "falling" and down and not up) or (trend == "rising" and up and not down)
        rows.append({"kind": kind, "file": str(f.relative_to(STEPS)), "trend": trend, "side": side,
                     "claims_down": int(down), "claims_up": int(up), "with_the_name": int(with_name),
                     "conditional": int(bool(CONDITION.search(c))), "claim": c[:500]})
    with open(HERE / "b28_claims.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    import collections
    k = collections.Counter((r["kind"], r["trend"], r["with_the_name"], r["conditional"]) for r in rows)
    for key in sorted(k):
        print(key, k[key])


if __name__ == "__main__":
    main()
