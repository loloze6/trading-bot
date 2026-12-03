"""A2's test (runs/A2_TEST_RUN.md): the portfolio by the combine card's rules 1 to 5 on the COMMON records, with
today's rule (the paying books) and with A2's (the paying books and the confirmed books failing Calmar alone,
books.json). update.py's select and its measures, unchanged. No model call, no engine.

WHY THIS CANNOT LEAK: it reads finished records after the fact; no rule reads a result beyond step 6's answer (here:
"failed on Calmar alone") and the sign of a book's return in its boxes."""
import json, sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
import combine as cb  # noqa: E402
import update as up  # noqa: E402

FALLING = (2022, 2025, 2026)


def line(day):
    s = cb.stats(day)
    f = up.at_fall(day)
    return {**s, "yearly_at_20pct_fall": f["yearly"] if f else None, "scale": f["scale"] if f else None}


def main():
    books = json.loads((cb.REG / "books.json").read_text())
    rows = {r["key"]: r for r in books}
    a2 = [k for k in json.loads((HERE / "books.json").read_text()) if up.has_common_record(rows[k])]
    res = [json.loads((STEPS / "orchestration" / "common_record" / rows[k]["run"] / f"{rows[k]['id']}.json").read_text()) for k in a2]
    print(f"A2's books with a common record: {len(a2)} of {len(json.loads((HERE / 'books.json').read_text()))}; "
          f"on the 25 coins: confirmed {sum(r['step5']['status'] == 'confirmed' for r in res)}, "
          f"profitable enough {sum(r['step6']['status'] == 'profitable enough' for r in res)}, "
          f"both {sum(r['step5']['status'] == 'confirmed' and r['step6']['status'] == 'profitable enough' for r in res)}")
    today = up.candidates(books)
    as_paying = {**rows, **{k: {**rows[k], "kind": "paying"} for k in a2}}
    out, days, picked = {}, {}, {}
    for name, keys, rw in (("today's rule", today, rows), ("A2's rule", sorted(today + a2), as_paying)):
        c, weights, boxes, crowd, log = up.select(keys, rw)
        day, over = cb.portfolio(weights, rw, up.COMMON)
        days[name], picked[name] = day, (weights, boxes)
        out[name] = {"candidates": len(keys), "strategies": len(weights), "from A2": sum(k in set(a2) for k in weights),
                     "box_counts": {f"{p} {s}": n for (p, s), n in sorted(crowd.items())},
                     "books": [{"key": k, "weight": round(w, 3), "a2": k in set(a2), "boxes": [f"{p} {s}" for p, s in boxes[k]]}
                               for k, w in sorted(weights.items(), key=lambda t: -t[1])]}
    same = days["today's rule"].index.intersection(days["A2's rule"].index)
    hold = up.holding(*[(picked["A2's rule"][0]), as_paying]).reindex(same)
    print(f"\non the same {len(same)} days:")
    print(f"{'':14} {'strategies':>10} {'Sharpe':>7} {'yearly %':>9} {'worst fall %':>12} {'Calmar':>7} {'at a 20 % fall %':>17}")
    for name in days:
        d = days[name].loc[same]
        out[name]["all"] = line(d)
        out[name]["by_year"] = {int(y): line(g) for y, g in d.groupby(d.index.year) if len(g) >= 100}
        s = out[name]["all"]
        print(f"{name:14} {out[name]['strategies']:10d} {s['sharpe']:7.2f} {100 * s['yearly']:9.1f} {100 * s['worst_fall']:12.1f} {s['calmar']:7.2f} {100 * s['yearly_at_20pct_fall']:17.1f}")
    h = cb.stats(hold)
    print(f"{'holding':14} {'':10} {h['sharpe']:7.2f} {100 * h['yearly']:9.1f} {100 * h['worst_fall']:12.1f}")
    print("\nby year, yearly return % (today's rule | A2's rule), and each one's worst fall %:")
    for y in sorted(out["today's rule"]["by_year"]):
        a, b = out["today's rule"]["by_year"][y], out["A2's rule"]["by_year"][y]
        print(f"  {y}{' *' if y in FALLING else '  '} {100 * a['yearly']:+7.1f} | {100 * b['yearly']:+7.1f}     fall {100 * a['worst_fall']:4.1f} | {100 * b['worst_fall']:4.1f}")
    t, n = set(picked["today's rule"][0]), picked["A2's rule"][0]
    print("\nentering with A2:")
    for k, w in n.items():
        if k not in t:
            print(f"  {w:.3f} {k[-66:]} | {[f'{p} {s}' for p, s in picked[chr(65) + chr(50) + chr(39) + 's rule'][1][k]]}")
    print("leaving with A2:", [k[-50:] for k in t if k not in n])
    print("strategies per box, today:", out["today's rule"]["box_counts"]); print("strategies per box, A2:", out["A2's rule"]["box_counts"])
    (HERE / "a2_test.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
