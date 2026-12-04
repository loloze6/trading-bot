"""Proof that each option's default is today's rule: v8 and v11 rebuilt by update.select (fit off) from their stored
candidates, compared with their stored portfolio.json, boxes.csv and measures.json; their analysis rerun (recent off)
into proof/<v>/, compared file by file with portfolio_analysis/<v>/. Read only (writes under this run's folder).
Writes proof_default.json."""
import filecmp, gzip, json, sys
from pathlib import Path
OUT = Path(__file__).resolve().parent
STEPS = OUT.parents[1]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import combine as cb, update as up, analyse_portfolio as A  # noqa: E402

rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
res = {}
for v in sys.argv[1:] or ["v8", "v11"]:
    folder = up.PORTFOLIOS / v
    p = json.loads((folder / "portfolio.json").read_text())
    c, weights, boxes, crowd, log = up.select(p["candidates"], rows)
    d = OUT / "proof" / v; d.mkdir(parents=True, exist_ok=True)
    c.to_csv(d / "boxes.csv", index=False)
    books = [{"key": k, "weight": round(w, 4), "boxes": [f"{a} {s}" for a, s in boxes[k]]}
             for k, w in sorted(weights.items(), key=lambda x: (-x[1], x[0]))]
    m = up.measure(weights, rows); m.pop("ready")
    stored = json.loads((folder / "measures.json").read_text())["portfolio_coins"]
    r = {"books_same": books == p["books"],
         "box_counts_same": {f"{a} {s}": n for (a, s), n in sorted(crowd.items())} == p["box_counts"],
         "left_out_same": log == p["left_out"],
         "boxes_csv_same": filecmp.cmp(d / "boxes.csv", folder / "boxes.csv", shallow=False),
         "measures_same": json.loads(json.dumps(m)) == stored,
         "sharpe": m["this version"]["sharpe"], "at_fall": m["this version"][up.AT_FALL]}
    if not r["measures_same"]:
        r["measures_diff"] = {k: (m["this version"].get(k), stored["this version"].get(k)) for k in stored["this version"]
                              if m["this version"].get(k) != stored["this version"].get(k)}
    A.analyse(v, out_dir=d / "analysis")
    files = {}
    for f in sorted((A.FUNC / v).iterdir()):
        g = d / "analysis" / f.name
        if f.suffix == ".gz":
            files[f.name] = g.exists() and gzip.open(f).read() == gzip.open(g).read()
        else:
            files[f.name] = g.exists() and filecmp.cmp(f, g, shallow=False)
    r["analysis_files_same"] = files
    res[v] = r
    print(v, json.dumps(r), flush=True)
json.dump(res, open(OUT / ("proof_default.json" if len(sys.argv) < 2 else f"proof_default_{'_'.join(sys.argv[1:])}.json"), "w"), indent=1)
