"""Measure (4): the time-split guard, as BOX_RULES_TIME_TEST_RUN.md (option A read on 2016-2021). For a version's
candidates: rule 2's box check (a return above 0 in each box rule 1 places the candidate in) read on windows 1 to 18
only, by each convention (today's; option (c), entry day in the box opened); step 5 on the common record as stored;
rules 1, 4 and 5 as in force (update.select, the convention's own cells). Each portfolio is judged on windows 19 to 32:
Sharpe, yearly, worst fall, yearly at a 20 % fall; each window's return at equal risk (the 20 %-fall scale of its own
windows 19-32); the windows where (c) beats today's, and the chance of at least that many by a coin toss.

  VENV_PYTHON runs/night_test_entry_day_box/time_split.py v8 v11       writes time_split.json
Why this cannot leak: finished records read after the fact; the choice reads windows 1-18 only.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[1]
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, boxes as bx, analyse_portfolio as A  # noqa: E402
EXPLORE = 18
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
C = {False: pd.read_csv(HERE / "cells_today.csv.gz"), True: pd.read_csv(HERE / "cells_entry_day.csv.gz")}


def early_box_returns(k, entry_day):
    """read_book's held coin-days and next-day returns (its convention), windows 1 to EXPLORE: mean by box."""
    rec = up.record_dir(rows[k]); b = bx.coin_days(rec)
    b["regime"] = bx.day_regimes(b, rec, bx.DATA)
    g = b.groupby(["coin", "window"])
    b["next_return"] = g.value.shift(-1) / b.value - 1
    if entry_day:
        nxt_pos, nxt_reg = g.position.shift(-1), g.regime.shift(-1)
        e = (b.position.abs() <= 1e-9) & (nxt_pos.abs() > 1e-9)
        b.loc[e, "position"] = nxt_pos[e]; b.loc[e, "regime"] = nxt_reg[e]
    h = b[b.regime.notna() & (b.position.abs() > 1e-9) & (b.window.str[1:].astype(int) <= EXPLORE)]
    side = np.where(h.position > 0, "long", "short")
    return h.assign(box=h.regime + " " + side).groupby("box").next_return.mean()


def admitted_early(keys, entry_day):
    c = C[entry_day]; ib = c[(c.in_boxes == True) & c.key.isin(keys)]  # noqa: E712
    out = []
    for k in keys:
        if cb.common_step5(rows[k]) != "confirmed":
            continue
        placed = [f"{p} {s}" for p, s in zip(ib[ib.key == k].regime, ib[ib.key == k].box_side)]
        if not placed:
            continue
        m = early_box_returns(k, entry_day)
        if all((m.get(x) is None) or (m.get(x) > 0) for x in placed):   # a box not seen before: kept, as the earlier test
            out.append(k)
    return out


def late(weights):
    d, _ = cb.portfolio(weights, rows, up.COMMON)
    wday = pd.concat([A.book_coin_days(rows[k])[["day", "w"]] for k in weights]).drop_duplicates("day").set_index("day").w
    wd = wday.reindex(d.index)
    d, wd = d[wd > EXPLORE], wd[wd > EXPLORE]
    a = up.at_fall(d)
    eq = (1 + d * a["scale"]).groupby(wd.to_numpy()).prod() - 1
    return {**cb.stats(d), "at_20pct_fall": a}, eq


out = {}
for v in sys.argv[1:]:
    keys = json.loads((up.PORTFOLIOS / v / "portfolio.json").read_text())["candidates"]
    res = {}
    for name, on in (("today", False), ("entry_day", True)):
        adm = admitted_early(keys, on)
        _, w, _, _, _ = up.select(adm, rows, c=C[on])
        m, eq = late(w)
        res[name] = {"admitted_early": len(adm), "books": sorted(w), "late": m, "eq": eq}
        print(v, name, len(adm), len(w), m, flush=True)
    a, b = res["today"]["eq"], res["entry_day"]["eq"]
    n = int((b > a + 1e-12).sum()); same = int((abs(b - a) <= 1e-12).sum())
    out[v] = {name: {k: x for k, x in r.items() if k != "eq"} | {"by_window_at_equal_risk": {int(w): round(float(x), 4) for w, x in r["eq"].items()}}
              for name, r in res.items()}
    out[v]["entry_day_beats_today"] = {"windows": n, "of": len(a), "equal": same, "luck": float(binom.sf(n - 1, len(a), 0.5))}
    out[v]["books_out_with_entry_day"] = sorted(set(res["today"]["books"]) - set(res["entry_day"]["books"]))
    out[v]["books_in_with_entry_day"] = sorted(set(res["entry_day"]["books"]) - set(res["today"]["books"]))
    print(v, out[v]["entry_day_beats_today"], flush=True)
(HERE / "time_split.json").write_text(json.dumps(out, indent=1, default=str))
