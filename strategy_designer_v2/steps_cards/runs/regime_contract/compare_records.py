"""REGIME_CONTRACT proof, no regime named: two records of the same plan (before and after the contract) compared file by
file. Gzipped files are compared decompressed. bars.csv.gz: each line of the after file must be the before line plus
the two regime columns (",<trend>,<agitation>"). Every other file: identical, or listed with its differing lines.

  python3 compare_records.py BEFORE AFTER
"""
import gzip, re, sys
from pathlib import Path

# What differs in every rerun of the engine (04_backtest/card.md): its run ids, its times, its temporary folders and
# the tree's git sha; blanked before comparing (the other differences then show).
RERUN = [(re.compile(r"\d{8}T\d{6}Z_[0-9a-f]+"), "<run id>"), (re.compile(r"20\d\d-\d\d-\d\dT[\d:.]+\+00:00"), "<time>"),
         (re.compile(r"/tmp/tmp\w+"), "<tmp>"), (re.compile(r'"git_sha": "[^"]*"'), '"git_sha": "<sha>"'),
         (re.compile(r'"(elapsed|duration)\w*": [\d.]+'), r'"\1": <s>')]


def text(p):
    t = (gzip.decompress(p.read_bytes()) if p.suffix == ".gz" else p.read_bytes()).decode(errors="replace")
    for r, w in RERUN:
        t = r.sub(w, t)
    return t


def main():
    before, after = Path(sys.argv[1]), Path(sys.argv[2])
    files = sorted({p.relative_to(before) for p in before.rglob("*") if p.is_file()} |
                   {p.relative_to(after) for p in after.rglob("*") if p.is_file()})
    same, bars_ok, other = 0, 0, {}
    for f in files:
        a, b = before / f, after / f
        if not a.exists() or not b.exists():
            other[str(f)] = ["only in " + ("after" if b.exists() else "before")]
            continue
        x, y = text(a), text(b)
        if f.name == "bars.csv.gz":
            xl, yl = x.splitlines(), y.splitlines()
            ok = len(xl) == len(yl) and yl[0] == xl[0] + ",regime_trend,regime_agitation" and all(
                l2.rsplit(",", 2)[0] == l1 for l1, l2 in zip(xl[1:], yl[1:]))
            bars_ok += ok
            if not ok:
                other[str(f)] = ["the engine's columns differ"]
            continue
        if x == y:
            same += 1
            continue
        xl, yl = x.splitlines(), y.splitlines()
        other[str(f)] = [l for l in yl if l not in xl][:3] + ["-- before: " + l for l in xl if l not in yl][:3]
    print(f"files: {len(files)}; identical: {same}; bars.csv.gz equal plus the two columns: {bars_ok}; other: {len(other)}")
    kinds = {}
    for f, d in other.items():
        kinds.setdefault(Path(f).name, []).append((f, d))
    for name, rows in kinds.items():
        print(f"- {name}: {len(rows)} differ; e.g. {rows[0][0]}: {rows[0][1]}")


if __name__ == "__main__":
    main()
