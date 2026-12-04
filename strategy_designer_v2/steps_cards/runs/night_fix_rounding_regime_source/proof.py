"""The proof (NIGHT_FIX_ROUNDING_REGIME_SOURCE_RUN.md): v8, v10 and v11 rebuilt (rules 1 to 5 from their own
candidates, step 11, the analysis) with the code before the fixes (BEFORE, by the night test's rebuild.py) and after
them (AFTER, by this run's rebuild.py): every file compared byte for byte; and AFTER against the stored versions
(`combine/portfolios/<v>/`, `portfolio_analysis/<v>/`), field by field where a file holds a time or a commit.

  python3 runs/night_fix_rounding_regime_source/proof.py BEFORE AFTER      writes proof.md
"""
import filecmp, gzip, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[1]
before, after = Path(sys.argv[1]), Path(sys.argv[2])
lines = ["# The proof: the versions rebuilt before and after the fixes", "",
         "| Version | Files | Identical before/after, byte for byte | Differing |", "|---|---|---|---|"]
for v in ("v8", "v10", "v11"):
    files = sorted(p.relative_to(before / v) for p in (before / v).rglob("*") if p.is_file())
    diff = [str(f) for f in files if not filecmp.cmp(before / v / f, after / v / f, shallow=False)]
    lines.append(f"| {v} | {len(files)} | {len(files) - len(diff)} | {', '.join(diff) or 'none'} |")
lines += ["", "Against the stored versions (AFTER; `portfolio.json` and `measures.json` by their fields, the stored files "
          "hold the time and commit they were built at):", "",
          "| Version | File | Same as stored | What differs |", "|---|---|---|---|"]
for v in ("v8", "v10", "v11"):
    sp, sa, a = STEPS / "orchestration/combine/portfolios" / v, STEPS / "orchestration/portfolio_analysis" / v, after / v
    def row(name, same, what=""):
        lines.append(f"| {v} | {name} | {'yes' if same else 'no'} | {what} |")
    row("boxes.csv", filecmp.cmp(sp / "boxes.csv", a / "boxes.csv", shallow=False))
    p, q = json.loads((sp / "portfolio.json").read_text()), json.loads((a / "portfolio.json").read_text())
    ks = [k for k in ("candidates", "rules", "books", "box_counts", "left_out") if p.get(k) != q.get(k)]
    row("portfolio.json (candidates, rules, books, box_counts, left_out)", not ks, ", ".join(ks))
    m, n = json.loads((sp / "measures.json").read_text()), json.loads((a / "measures.json").read_text())
    ks = [k for k in m if k not in ("final_test",) and m.get(k) != n.get(k)] + [f"stored only: {k}" for k in m if k not in n]
    row("measures.json", not [k for k in ks if not k.startswith("stored only")], ", ".join(ks))
    for f in ("periods.csv", "contributions.csv.gz", "supply.csv", "direction.json", "analysis.md"):
        same = filecmp.cmp(sa / f, a / "analysis" / f, shallow=False)
        what = ""
        if not same and f == "contributions.csv.gz":
            same = gzip.decompress((sa / f).read_bytes()) == gzip.decompress((a / "analysis" / f).read_bytes())
            what = "the same rows (gzip header only)" if same else ""
        if not same and f == "direction.json":
            d, e = json.loads((sa / f).read_text()), json.loads((a / "analysis" / f).read_text())
            what = "differs in: " + ", ".join(k for k in set(d) | set(e) if d.get(k) != e.get(k))
        row(f"analysis/{f}", same, what)
(HERE / "proof.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
