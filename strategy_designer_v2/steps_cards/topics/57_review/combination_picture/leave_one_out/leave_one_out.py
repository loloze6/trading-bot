"""Leave-one-out picture (runs/COMBINATION_PICTURE_LEAVE_ONE_OUT_RUN.md): for each strategy of v7 and of the strict
portfolio, the portfolio (a) without it, other weights unchanged, (b) rebuilt by rules 1 to 5 without it.
Reads finished records with the workflow's own functions, in memory; writes only into this folder.
  VENV_PYTHON leave_one_out.py
Why this cannot leak: finished records read after the fact; no rule reads a result beyond step 6's answer and the
sign of a book's return in its boxes."""
import functools, json, sys
from pathlib import Path
import numpy as np, pandas as pd

OUT = Path(__file__).resolve().parent
STEPS = OUT.parents[3]
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper", "orchestration/ideas_similarities_check/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, addition as ad  # noqa: E402
import analyse_portfolio as A  # noqa: E402
import ideas_similarities_check as isc  # noqa: E402

# caches in memory (the same functions, each record read once)
_cdr = functools.lru_cache(None)(lambda run, rid, records: cb.__dict__["_orig_cdr"]({"run": run, "id": rid}, records))
cb._orig_cdr = cb.coin_day_regimes
cb.coin_day_regimes = lambda r, records="", data=None: _cdr(r["run"], r["id"], records)
_cr = functools.lru_cache(None)(lambda run, rid, records: cb.__dict__["_orig_cr"]({"run": run, "id": rid}, records))
cb._orig_cr = cb.coin_returns
cb.coin_returns = lambda r, records="": (lambda x: None if x is None else x.copy())(_cr(r["run"], r["id"], records))
_sdc = {}
_orig_sdc = cb.shared_days_correlation
def _sdc_cached(a, b, regimes):
    k = (id(a), id(b), frozenset(regimes))
    if k not in _sdc:
        _sdc[k] = _orig_sdc(a, b, regimes)
    return _sdc[k]
cb.shared_days_correlation = _sdc_cached

books = json.loads((cb.REG / "books.json").read_text())
rows = {r["key"]: r for r in books}
v7 = json.loads((cb.FUNC / "portfolios" / "v7" / "portfolio.json").read_text())
CAND = v7["candidates"]
alone = {}
for k in CAND:
    r = rows[k]
    d = json.loads((STEPS / "orchestration" / "common_record" / r["run"] / f"{r['id']}.json").read_text())
    m = {x["measure"]: x["value"] for x in d["step6"]["measures"]}
    alone[k] = {"step5": d["step5"]["status"], "step6": d["step6"]["status"], "sharpe": m.get("sharpe_min"),
                "calmar": m.get("calmar_min"), "regime": isc.book_regime(r, STEPS) or "none", "side": r.get("side")}
    alone[k]["paying"] = alone[k]["step5"] == "confirmed" and alone[k]["step6"] == "profitable enough"
STRICT = [k for k in CAND if alone[k]["paying"]]
print("candidates", len(CAND), "strict", len(STRICT), flush=True)
cells = up.cells(rows, CAND)
FALLING = {7, 8, 9, 12, 17, 18, 19, 20, 21, 23, 26, 28, 30, 31}      # fixed in the run file, from v7's periods.csv
BARS = A.rule_bars()


def select(keys):
    return up.select(keys, rows, c=cells)[1]


def read(w):
    """The workflow's measures of weights w, and its windows."""
    m = up.measure(w, rows)["this version"]
    day, _ = cb.portfolio(w, rows, up.COMMON)
    hold = up.holding(w, rows)
    win = ad.window_of(day.index)
    day = day[win.notna().to_numpy()]; win = win.dropna().astype(int)
    scale = m[up.AT_FALL]["scale"]
    per = A.periods(pd.DataFrame({"day": day.index, "ret": day.to_numpy(), "w": win.to_numpy()}), hold, BARS)
    eq = {int(w_): float(np.prod(1 + scale * day[(win == w_).to_numpy()].fillna(0).to_numpy()) - 1) for w_ in sorted(win.unique())}
    return {"sharpe": m["sharpe"], "fall": m["worst_fall"], "yearly": m["yearly"], "at20": m[up.AT_FALL]["yearly"],
            "scale": scale, "weak": sorted(p["window"] for p in per if p["weak"]),
            "win_sharpe": {int(p["window"]): p["sharpe"] for p in per}, "win_eq": eq,
            "falling_eq": float(np.mean([eq[x] for x in FALLING if x in eq]))}


def compare(full, less):
    ws = sorted(set(full["win_eq"]) & set(less["win_eq"]))
    return {"usefulness": full["at20"] - less["at20"], "d_sharpe": full["sharpe"] - less["sharpe"],
            "d_fall": full["fall"] - less["fall"],
            "better_with": sum(full["win_eq"][x] > less["win_eq"][x] for x in ws), "windows": len(ws),
            "better_with_sharpe": sum(full["win_sharpe"][x] > less["win_sharpe"][x] for x in ws),
            "d_weak": len(full["weak"]) - len(less["weak"]), "d_falling_eq": full["falling_eq"] - less["falling_eq"],
            "weak_with": full["weak"], "weak_without": less["weak"]}


def verdict(n):
    return "helps" if n >= 22 else "hurts" if n <= 10 else "neutral"


def picture(name, keys, weights):
    full = read(weights)
    print(name, len(weights), {k: full[k] for k in ("sharpe", "fall", "at20", "weak")}, flush=True)
    out = {"name": name, "candidates": len(keys), "weights": weights, "measures": full, "strategies": []}
    for s, ws in sorted(weights.items(), key=lambda x: -x[1]):
        a_w = {k: v for k, v in weights.items() if k != s}
        a = compare(full, read(a_w))
        b_w = select([k for k in keys if k != s])
        b = compare(full, read(b_w))
        row = {"key": s, "weight": ws, **alone[s], "a": a, "verdict": verdict(a["better_with"]),
               "b": b, "b_verdict": verdict(b["better_with"]),
               "b_entered": sorted(set(b_w) - set(weights)), "b_left": sorted(set(weights) - set(b_w) - {s}),
               "b_reweighted": sum(1 for k in set(b_w) & set(weights) if abs(b_w[k] - weights[k]) > 1e-9)}
        out["strategies"].append(row)
        print(f"  {s[:70]} w {ws:.3f} paying {row['paying']} | a: use {a['usefulness']:+.3f} better {a['better_with']}/32 {row['verdict']} "
              f"| b: use {b['usefulness']:+.3f} better {b['better_with']}/32 in {len(row['b_entered'])} out {len(row['b_left'])}", flush=True)
        (OUT / "results.json").write_text(json.dumps(RES | {name: out}, indent=1, default=float))
    return out


RES = {}
w7 = select(CAND)
stored = {b["key"]: b["weight"] for b in v7["books"]}
same = set(w7) == set(stored) and all(abs(w7[k] - stored[k]) < 1e-4 for k in stored)
print("v7 rebuilt in memory equals portfolio.json:", same, flush=True)
RES["proof"] = {"v7_rebuilt_equals_stored": same}
RES["v7"] = picture("v7", CAND, stored)
RES["strict"] = picture("strict", STRICT, select(STRICT))
RES["alone"] = alone
(OUT / "results.json").write_text(json.dumps(RES, indent=1, default=float))
print("done", flush=True)
