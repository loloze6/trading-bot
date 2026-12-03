"""A2's picture (topics/NEXT_STEPS.md A2; runs/A2_PICTURE_RUN.md): what the portfolio becomes when confirmed
strategies that failed step 6 on Calmar alone are admitted. No model call, no engine: the register's books, each
book's own research record (the bot's backtest, its committed chart file) and its step 6 check; the portfolio built by
the combine card's rules 1 to 5 (combine.py's `choose`, unchanged), three times, with three admission rules.

Read on the RESEARCH records (each book on its own run's coins and windows), not on the common records: the
confirmed books that do not pay have no common record. So the numbers compare the three portfolios with each other;
they are not version v4's numbers.

WHY THIS CANNOT LEAK: it reads finished records after the fact; a book's box on a day uses closes up to that day."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
import combine as cb  # noqa: E402
import boxes as bx  # noqa: E402

_daily = {}


def failed(r):
    f = STEPS / "06_profitability" / r["run"] / "checks" / r["id"] / "result.json"
    if not f.exists():
        return None
    return sorted(m["measure"] for m in json.loads(f.read_text()).get("measures", []) if not m.get("passed"))


def daily(r):
    """A book's daily return on its research record: the mean over its coins."""
    if r["key"] not in _daily:
        cr = cb.coin_returns(r)
        _daily[r["key"]] = None if cr is None else cr[~cr.index.duplicated()].ret.groupby(level="day").mean()
    return _daily[r["key"]]


def main():
    books = json.loads((cb.REG / "books.json").read_text())
    rows = {r["key"]: r for r in books}
    cells, cls = [], {}
    for r in books:
        f = failed(r)
        cls[r["key"]] = ("paying" if r["kind"] == "paying" else "no step 6 check" if f is None
                         else "fails Calmar alone" if f == ["calmar_min"] else "fails more")
        res = bx.read_book(STEPS / "04_backtest" / r["run"] / "backtests" / r["id"])
        if res is None:
            cls[r["key"]] += " (no record here)"; continue
        for (p, s), v in res["cells"].items():
            cells.append({"key": r["key"], "profile": p, "box_side": s, **v, "in_boxes": (p, s) in res["boxes"],
                          "return_in_boxes": res["return_in_boxes"]})
    cells = pd.DataFrame(cells)
    print("books:", pd.Series(cls).value_counts().to_dict())

    def related(a, b):
        j = pd.concat([daily(rows[a]), daily(rows[b])], axis=1, join="inner").dropna()
        return len(j) >= cb.MIN_DAYS and abs(j.corr().iloc[0, 1]) >= cb.RELATED

    out, chosen, ports = {}, {}, {}
    for name, admit in (("paying only (the rule today)", {"paying"}),
                        ("with those failing Calmar alone (A2)", {"paying", "fails Calmar alone"}),
                        ("with every confirmed strategy", {"paying", "fails Calmar alone", "fails more"})):
        bk = [{**r, "kind": "paying" if cls[r["key"]] in admit else "confirmed"} for r in books]
        w, boxes, crowd, log = cb.choose(bk, cells, related=related)
        port, over = cb.portfolio(w, rows)
        chosen[name] = (w, boxes)
        ports[name] = port
        st = cb.stats(port)
        by = {int(y): cb.stats(g) for y, g in port.groupby(port.index.year) if len(g) >= 100}
        out[name] = {"strategies": len(w), "of which not paying alone": sum(cls[k] != "paying" for k in w), **st,
                     "by_year": {y: {"yearly": s["yearly"], "sharpe": s["sharpe"]} for y, s in by.items()},
                     "books": [{"key": k, "weight": round(x, 3), "class": cls[k], "boxes": [f"{p} {s}" for p, s in boxes[k]]}
                               for k, x in sorted(w.items(), key=lambda t: -t[1])],
                     "box_counts": {f"{p} {s}": n for (p, s), n in sorted(crowd.items())}}
        print(f"\n== {name}: {len(w)} strategies ({out[name]['of which not paying alone']} not paying alone); "
              f"Sharpe {st['sharpe']}, yearly {100 * st['yearly']:.1f} %, worst fall {100 * st['worst_fall']:.1f} %, Calmar {st['calmar']}, {st['days']} days")
        print("   by year (yearly return %): " + "  ".join(f"{y}: {100 * s['yearly']:+.1f}" for y, s in sorted(out[name]["by_year"].items())))
        print("   strategies per box: " + ", ".join(f"{b} {n}" for b, n in out[name]["box_counts"].items()))
    days = ports["paying only (the rule today)"].index       # the same days for the three: those of today's rule
    print("\non the same days (those the portfolio of today's rule has):")
    for name, port in ports.items():
        st = cb.stats(port.reindex(days))
        out[name]["on_the_same_days"] = st
        print(f"   {name}: Sharpe {st['sharpe']}, yearly {100 * st['yearly']:.1f} %, worst fall {100 * st['worst_fall']:.1f} %, Calmar {st['calmar']}, at a 20 % fall {100 * st['yearly'] * 0.20 / st['worst_fall']:.0f} % a year")
    base = set(chosen["paying only (the rule today)"][0])
    a2 = chosen["with those failing Calmar alone (A2)"][0]
    print("\nentering with A2:")
    for k in a2:
        if k not in base:
            print(f"   {a2[k]:.3f} {k[-70:]} | {[f'{p} {s}' for p, s in chosen['with those failing Calmar alone (A2)'][1][k]]}")
    print("leaving with A2:", [k[-50:] for k in base if k not in a2])
    (HERE / "a2_picture.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
