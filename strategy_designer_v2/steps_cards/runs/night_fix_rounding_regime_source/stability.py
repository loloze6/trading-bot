"""Defect 2's stability check (NIGHT_FIX_ROUNDING_REGIME_SOURCE_RUN.md): the need's coin-day regime and the need per
box, for several sets of books, with the code as it is (run once before the fix, once after).

Sets: v8, v10, v11 (their stored books and weights), v8 rebuilt with the night test's (c) (13 books, two daily books
out), and v11 minus each of its books in turn. For each set: the need per box (every window), and each coin-day's
need regime. Then: the coin-days held by two sets whose need regime differs (by pair, against v11), and the need of
v11 recomputed on each set's coin-days (if the need depends only on the coin-days, it equals the set's own need).

  VENV_PYTHON runs/night_fix_rounding_regime_source/stability.py LABEL     writes stability_<LABEL>.json and
                                                                             need_regimes_<LABEL>.csv.gz
Why this cannot leak: finished records read after the fact; no decision reads what it writes.
"""
import json, sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper", "common"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, analyse_portfolio as A  # noqa: E402

label = sys.argv[1]
_orig_coin_returns = cb.coin_returns
_crc = {}


def _cr(r, records=""):
    """cb.coin_returns read once per book (the same function, cached)."""
    if (r["key"], records) not in _crc:
        _crc[(r["key"], records)] = _orig_coin_returns(r, records)
    x = _crc[(r["key"], records)]
    return None if x is None else x.copy()


cb.coin_returns = _cr
ROWS = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
_bcd = {}


def book_cd(k):
    if k not in _bcd:
        _bcd[k] = A.book_coin_days(ROWS[k])
    return _bcd[k]


def weights_of(folder):
    return {b["key"]: b["weight"] for b in json.loads((folder / "portfolio.json").read_text())["books"]}


def need_of(weights):
    """(need per box, the coin-days' need regime) for a set of books, as analyse_portfolio reads them."""
    c = A.weighted({k: (w, book_cd(k)) for k, w in weights.items()})
    for q in A.FIRST:                     # the kinds' take is not read here: every strategy's kind "none"
        c[q] = "none"
    wday = c.groupby("day").w.first()
    hcd = A.holding_by_coin_day(weights, ROWS, c, wday, [])
    every = sorted(int(w) for w in c.w.unique())
    need, sup, _ = A.money(hcd, c, every)
    return ({f"{p} {s}": round(v, 2) for (p, s), v in need.items()},
            {f"{p} {s}": round(v, 2) for (p, s), v in sup.items()}, hcd, c)


sets = {v: weights_of(up.PORTFOLIOS / v) for v in ("v8", "v10", "v11")}
sets["v8 with (c), 13 books"] = weights_of(STEPS / "runs/night_test_entry_day_box/versions/entry_day/v8")
for k in sets["v11"]:
    sets[f"v11 minus {k.split('__')[1][:40]}"] = {x: w for x, w in sets["v11"].items() if x != k}

out, regs = {"label": label, "sets": {}}, {}
for name, w in sets.items():
    need, sup, hcd, c = need_of(w)
    regs[name] = hcd.set_index(["coin", "day"]).regime
    out["sets"][name] = {"books": len(w), "coin_days": len(hcd), "need": need, "supply": sup}
    print(label, name, len(w), len(hcd), need["rising agitated long"], need["choppy agitated long"], flush=True)

ref = regs["v11"]
for name, r in regs.items():
    j = pd.concat([ref.rename("v11"), r.rename("other")], axis=1, join="inner")
    diff = ~((j.v11 == j.other) | (j.v11.isna() & j.other.isna()))
    out["sets"][name]["coin_days_shared_with_v11"] = len(j)
    out["sets"][name]["shared_coin_days_whose_need_regime_differs_from_v11"] = int(diff.sum())
pd.concat(regs, names=["set"]).rename("regime").reset_index().query("set in ['v8', 'v10', 'v11', 'v8 with (c), 13 books']") \
    .to_csv(HERE / f"need_regimes_{label}.csv.gz", index=False, compression={"method": "gzip", "mtime": 0})
(HERE / f"stability_{label}.json").write_text(json.dumps(out, indent=1))
