"""DIRECTION_BY_MONEY_BUILD_RUN, proofs (b) and (c): the direction by the money (common/direction.md, 2026-12-02) on v6,
on the one-generation portfolio ("no rule 3, shared days 0.6") and on v8, with the old rule's answer beside, by the
analysis's own functions. Writes out/proof.md (and out/proof.json).

  VENV_PYTHON runs/direction_by_money/proof.py

Why this cannot leak: finished records read after the fact; the regime of a coin-day is the one known at the previous
close; nothing here feeds a decision (the analysis of a version does, after the merge).
"""
import json, sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio as A  # noqa: E402

OUT = HERE / "out"
ONE_GEN = STEPS / "runs" / "portfolio_rules_quick" / "one_generation.json"


def rows_for(keys):
    books = {r["key"]: r for r in json.loads((A.cb.REG / "books.json").read_text())}
    return {k: books.get(k, {"key": k, "run": k.split("__", 1)[0], "id": k.split("__", 1)[1]}) for k in keys}


def read(name, weights):
    rows = rows_for(weights)
    c = A.contributions(weights, rows)
    port_cd, _ = A.cb.per_coin(weights, rows, A.up.COMMON)
    port = port_cd.groupby(level="day").mean().dropna()
    hold = A.up.holding(weights, rows)
    wday = c.groupby("day").w.first()
    daily = pd.DataFrame({"day": port.index, "ret": port.to_numpy(), "w": wday.reindex(port.index).to_numpy()})
    per = A.periods(daily, hold, A.rule_bars())
    weak = [int(p["window"]) for p in per if p["weak"]]
    cat = {k: A.category_of(rows[k]) for k in weights}
    for q in A.FIRST:
        c[q] = c.key.map(lambda k: cat[k].get(q, "") or "none")
    hcd = A.holding_by_coin_day(weights, rows, c, wday, weak)
    every = sorted(int(w) for w in c.w.unique())
    d = A.direction(*A.money(hcd, c, weak or every), {"read_on": "the weak windows", "weak_windows": weak}, [])
    e = A.direction(*A.money(hcd, c, every), {"read_on": "every window"}, [])
    falling = [int(p["window"]) for p in per if p["holding_return"] is not None and p["holding_return"] < -0.10]
    f = A.direction(*A.money(hcd, c, falling), {"read_on": "falling-market windows", "weak_windows": falling}, [])
    return {"name": name, "strategies": len(weights), "weak": weak, "falling": falling, "direction": d, "every": e,
            "falling_market": f, "sum_check": float(c.contribution.sum() - port.sum())}


def md(r, old):
    d = r["direction"]
    out = [f"## {r['name']} ({r['strategies']} strategies)", "",
           f"Weak windows: {', '.join(f'w{w}' for w in r['weak'])}. Contributions minus the portfolio's sum: {r['sum_check']:.1e}.", "",
           f"**The new rule: {A.box_or_none(d)}**" + (f" (need {d['table'][0]['need']:+.2f}, supply {d['table'][0]['supply']:+.2f}, "
                                                      f"score {d['table'][0]['score']:+.2f})" if d["regime"] else f" ({d.get('none')})")
           + f"; the old rule: {old}. With every window: {A.box_or_none(r['every'])}; on the falling-market windows "
             f"({', '.join(f'w{w}' for w in r['falling'])}): {A.box_or_none(r['falling_market'])}.", "",
           A.TB.money_table_md(d["table"]), ""]
    if d["regime"]:
        for q, k in d["kinds"].items():
            out += [f"- kinds, {q.replace('_', ' ')}: {', '.join(k['values'])} (score {k['score']:+.2f}); taken: "
                    + "; ".join(f"{x['value']} {x['took']:+.2f}" for x in k["cells"] if x["took"])]
    return "\n".join(out) + "\n"


def main():
    OUT.mkdir(exist_ok=True)
    port = lambda v: {b["key"]: b["weight"] for b in json.loads((STEPS / "orchestration/combine/portfolios" / v / "portfolio.json").read_text())["books"]}
    old = lambda v: (lambda d: f"{d['regime']}, {d['side']}")(json.loads((STEPS / "orchestration/portfolio_analysis" / v / "direction.json").read_text()))
    sets = [("v6", port("v6"), old("v6")),
            ("one generation (no rule 3, shared days 0.6)", json.loads(ONE_GEN.read_text())["no rule 3, shared days 0.6"]["books"],
             "falling calm, long (REGIME_OR_STRATEGY_PICTURE_RUN, Q1)"),
            ("v8", port("v8"), old("v8"))]
    res, text = [], ["# The direction by the money: proofs (b) and (c) (`proof.py`)", ""]
    for name, w, o in sets:
        r = read(name, w)
        res.append(r)
        text.append(md(r, o))
        print(name, A.box_or_none(r["direction"]), r["direction"]["table"][:2], flush=True)
    (OUT / "proof.md").write_text("\n".join(text))
    (OUT / "proof.json").write_text(json.dumps(res, indent=1, default=str) + "\n")


if __name__ == "__main__":
    main()
