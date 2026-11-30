"""What the categories say about results (runs/B21_RUN.md, second part). Reads ideas.csv only; no model call."""
import csv, collections, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "ideas.csv")))
for r in rows:
    name = r["idea"]
    m = re.match(r"(\d+-\d+)", name)
    r["root"] = m.group(1) if m else name
    r["depth"] = len(re.findall(r"\.[a-z]\d+(?=[._]|$)", name))     # a refinement is a ".b1"-like step, in the short or the long form of the name
    for k in ("confirmed", "paying", "common_paying"):
        r[k] = int(r[k] or 0)
N = len(rows)


def line(name, sel):
    n = len(sel)
    if not n:
        return
    c, p, q = (sum(r[k] for r in sel) for k in ("confirmed", "paying", "common_paying"))
    roots = len({r["root"] for r in sel}); rq = len({r["root"] for r in sel if r["common_paying"]})
    flag = " (under 30)" if n < 30 else ""
    print(f"| {name}{flag} | {n} | {100 * c / n:.0f} % | {100 * p / n:.1f} % | {100 * q / n:.1f} % ({q}) | {roots} | {rq} |")


def table(title, key, sel=rows, split=True):
    print(f"\n### {title}\n| | Ideas | Confirmed | Paying | Paying on the common record | Starting ideas | ... with a book paying on the common record |\n|---|---|---|---|---|---|---|")
    vals = collections.Counter()
    for r in sel:
        for v in (r[key].split(" + ") if split else [r[key]]):
            vals[v] += 1
    for v, _ in vals.most_common():
        line(v, [r for r in sel if (v in r[key].split(" + ") if split else r[key] == v)])
    line("all", sel)


print(f"{N} ideas; {len({r['root'] for r in rows})} starting ideas (the number before the first refinement letter)")
for title, key, split in (("1. Information (exclusive combination)", "information", False), ("2. Source of return (exclusive combination)", "source_of_return", False),
                          ("4. Horizon", "horizon", False), ("5. Method", "method", False), ("The signal's form", "signal_form", True)):
    table(title, key, rows, split)
print("\n## Diving in: by how many refinements stand between the idea and its starting idea")
print("| Refinements | Ideas | Confirmed | Paying | Paying on the common record | Starting ideas | ... with a book paying on the common record |\n|---|---|---|---|---|---|---|")
for d in (0, 1, 2, 3):
    line(f"{d}", [r for r in rows if r["depth"] == d])
line("4 and more", [r for r in rows if r["depth"] >= 4])
pay = [r for r in rows if r["common_paying"]]
by_root = collections.Counter(r["root"] for r in pay)
print(f"\nThe {len(pay)} books paying on the common record come from {len(by_root)} starting ideas; the 5 largest hold {sum(n for _, n in by_root.most_common(5))}: {by_root.most_common(5)}")
first = [r for r in rows if r["depth"] == 0]
print(f"\n## Varying: FIRST ideas only ({len(first)})")
for title, key, split in (("Source of return, first ideas", "source_of_return", False), ("Information, first ideas", "information", False), ("Horizon, first ideas", "horizon", False)):
    table(title, key, first, split)
print("\n## Crossing: source of return by horizon (ideas; paying on the common record)")
src = ["trend", "reversal", "seasonality", "none named by the config"]; hor = ["within a day", "days", "weeks", "months"]
print("| | " + " | ".join(hor) + " |\n|---|" + "---|" * len(hor))
for s in src:
    cells = []
    for h in hor:
        sel = [r for r in rows if s in r["source_of_return"].split(" + ") and r["horizon"] == h]
        cells.append(f"{len(sel)}; {sum(r['common_paying'] for r in sel)}" if sel else "·")
    print(f"| {s} | " + " | ".join(cells) + " |")
