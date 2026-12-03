"""A17 (runs/A17_RUN.md): the portfolio on the common records with four lists of candidates. update.py's select and
measures, unchanged. No model call, no engine. WHY THIS CANNOT LEAK: finished records read after the fact."""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper")); sys.path.insert(0, str(HERE))
import combine as cb  # noqa: E402
import update as up  # noqa: E402
from a2_test import line, FALLING  # noqa: E402


def common(r):
    return json.loads((STEPS / "orchestration" / "common_record" / r["run"] / f"{r['id']}.json").read_text())


def main():
    books = json.loads((cb.REG / "books.json").read_text())
    rows = {r["key"]: r for r in books}
    good = lambda k: (c := common(rows[k]))["step5"]["status"] == "confirmed" and c["step6"]["status"] == "profitable enough"
    today = up.candidates(books)
    a2 = [k for k in json.loads((HERE / "books.json").read_text()) if up.has_common_record(rows[k])]
    the26 = sorted(k for k in a2 if good(k))
    the81 = sorted(k for k in today if good(k))
    lists = {"today's rule": today, "today's, and the 26": sorted(today + the26),
             "one rule: the common record decides": sorted(the81 + the26), "today's, less those failing on 25": the81}
    rw = {**rows, **{k: {**rows[k], "kind": "paying"} for k in the26}}
    cells = up.cells(rw, sorted(set(today) | set(the26)))
    days, out, w = {}, {}, {}
    for name, keys in lists.items():
        _, weights, boxes, crowd, log = up.select(keys, rw, c=cells)
        days[name], _ = cb.portfolio(weights, rw, up.COMMON)
        w[name] = weights
        out[name] = {"candidates": len(keys), "strategies": len(weights), "of the 26": sum(k in set(the26) for k in weights),
                     "books": [{"key": k, "weight": round(x, 3), "of_the_26": k in set(the26), "boxes": [f"{p} {s}" for p, s in boxes[k]]}
                               for k, x in sorted(weights.items(), key=lambda t: -t[1])]}
    same = None
    for d in days.values():
        same = d.index if same is None else same.intersection(d.index)
    print(f"on the same {len(same)} days:")
    print(f"{'':38} {'cand.':>5} {'strat.':>6} {'of 26':>5} {'Sharpe':>7} {'yearly %':>9} {'worst fall %':>12} {'at 20 % fall %':>15}   2022   2025   2026")
    for name, d in days.items():
        d = d.loc[same]
        out[name]["all"] = line(d)
        out[name]["by_year"] = {int(y): line(g) for y, g in d.groupby(d.index.year) if len(g) >= 100}
        s, by = out[name]["all"], out[name]["by_year"]
        print(f"{name:38} {out[name]['candidates']:5d} {out[name]['strategies']:6d} {out[name]['of the 26']:5d} {s['sharpe']:7.2f} {100 * s['yearly']:9.1f} {100 * s['worst_fall']:12.1f} {100 * s['yearly_at_20pct_fall']:15.1f}  "
              + " ".join(f"{100 * by[y]['yearly']:+6.1f}" for y in FALLING))
    print("\nby year, yearly return %:")
    for y in sorted(out["today's rule"]["by_year"]):
        print(f"  {y}{' *' if y in FALLING else '  '} " + " | ".join(f"{100 * out[n]['by_year'][y]['yearly']:+7.1f}" for n in lists))
    t = set(w["today's rule"])
    for n in list(lists)[1:]:
        print(f"\n{n}: enter {[k[-44:] for k in w[n] if k not in t]}\n   leave {[k[-44:] for k in t if k not in w[n]]}")
    (HERE / "a17_test.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
