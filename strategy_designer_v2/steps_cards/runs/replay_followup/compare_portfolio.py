"""REPLAY_FOLLOWUP part 4: the portfolio compared, nothing published. Today's candidates (combine's step 10 list:
paying register books with a common record) through combine's rules 1 to 5 (`update.select`, the boxes of the regime
in force, read from the records' columns), against the same candidates plus the replay's books that have a common
record (part 3: `orchestration/common_record/replay_<run>/<id>.json`), each given a register-like row in memory (kind
`paying`: step 5 confirmed and step 6 profitable enough on its own record; its side by the register's rule on that
record, `book_side`; made at its common record's time, so it comes after today's books in rule 4's order). Both measured
by `update.measure` (calendar days, the portfolio coins) and by the portfolio's analysis (`analyse_portfolio.analyse`,
its files written under OUT/<name>/, never in portfolios/ or portfolio_analysis/).
  python3 compare_portfolio.py OUT_DIR
Why this cannot leak: finished records read after the fact; no rule reads a result beyond step 6's answer and the
sign of a book's return in its boxes."""
import json, sys
from pathlib import Path
import pandas as pd
STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
sys.path.insert(0, str(STEPS / "orchestration/portfolio_analysis/helper"))
sys.path.insert(0, str(STEPS / "orchestration/ideas_similarities_check/helper"))
import update as up, combine as cb  # noqa: E402
import analyse_portfolio as A  # noqa: E402
from ideas_similarities_check import book_side  # noqa: E402

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
books = json.loads((cb.REG / "books.json").read_text())
rows = {r["key"]: r for r in books}
base = up.candidates(books)
new = []
for f in sorted((STEPS / "orchestration/common_record").glob("replay_*/*.json")):
    r = json.loads(f.read_text())
    run, rid = f.parent.name, f.stem
    key = f"{run}__{rid}"
    rows[key] = {"key": key, "run": run, "id": rid, "bar": rid.rsplit("_", 1)[1], "kind": "paying",
                 "side": book_side(STEPS / "04_backtest" / run / "backtests" / rid), "made_utc": r.get("made_utc", ""),
                 "common_step5": r["step5"]["status"], "common_step6": r["step6"]["status"]}
    if up.has_common_record(rows[key]):
        new.append(key)
res = {}
for name, keys in (("baseline", base), ("with the replay's books", sorted(base + new))):
    c, weights, boxes, crowd, log = up.select(keys, rows)
    m = up.measure(weights, rows)
    day, _ = cb.portfolio(weights, rows, up.COMMON)
    by_year = day.groupby(day.index.year).apply(lambda r: float((1 + r).prod() - 1))
    res[name] = {"candidates": len(keys), "books": {k: round(w, 4) for k, w in sorted(weights.items(), key=lambda x: (-x[1], x[0]))},
                 "weights_sum": round(sum(weights.values()), 4), "boxes": {k: [f"{p} {s}" for p, s in v] for k, v in boxes.items()},
                 "box_counts": {f"{p} {s}": n for (p, s), n in sorted(crowd.items())},
                 "left_out_new": [l for l in log if any(n in l for n in new)],
                 "measures": m, "by_year": {int(y): round(x, 4) for y, x in by_year.items()}}
    p = {"version": name, "books": [{"key": k, "weight": w} for k, w in weights.items()], "candidates": keys}
    A.version = lambda v, steps=STEPS, p=p: (p, rows, {b["key"]: b["weight"] for b in p["books"]})
    A.FUNC = out                                           # the analysis's INDEX.md, written beside, not in portfolio_analysis/
    a = A.analyse(name, out_dir=out / name.replace(" ", "_").replace("'", ""))
    res[name]["periods"] = a["periods"]
    res[name]["direction"] = {k: a["direction"][k] for k in ("regime", "side")}
res["new_books"] = {k: {x: rows[k][x] for x in ("side", "common_step5", "common_step6")} for k in new}
(out / "compare.json").write_text(json.dumps(res, indent=1, default=str) + "\n")
for name in ("baseline", "with the replay's books"):
    r = res[name]; v = r["measures"]["this version"]
    print(f"{name}: {r['candidates']} candidates, {len(r['books'])} books kept, weights {r['weights_sum']}; Sharpe {v['sharpe']}, "
          f"yearly {v['yearly']:+.1%}, worst fall {v['worst_fall']:.1%}; weak windows {[p['window'] for p in r['periods'] if p['weak']]}")
kept_new = [k for k in res["with the replay's books"]["books"] if k in new]
print(f"replay's books with a common record: {len(new)}; kept: {len(kept_new)}: {kept_new}")
