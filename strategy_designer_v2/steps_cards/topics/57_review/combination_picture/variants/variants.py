"""Combination picture, variants (runs/COMBINATION_PICTURE_VARIANTS_RUN.md): v7's 122 candidates, the workflow's own
functions, one change per variant (admission strict or not; rule 4's bar 0.6, 0.8 or off; rule 5 or risk weights).
Reads finished records only; writes nothing in portfolios/ or portfolio_analysis/.

  VENV_PYTHON variants.py OUT_DIR        (OUT_DIR: where the analysis's large files go, e.g. the scratchpad)
Writes beside this file: results.json, windows.csv, coverage_box.csv, coverage_window.csv, contributions_box.csv.
Why this cannot leak: finished records read after the fact; no decision of any strategy reads them."""
import json, sys, itertools, pickle
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[3]
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper", "orchestration/ideas_similarities_check/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, boxes as bx
import analyse_portfolio as A

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
A.FUNC = OUT                     # the analysis writes its INDEX line here, not in portfolio_analysis/
CACHE = OUT / "cache.pkl"
books = json.loads((cb.REG / "books.json").read_text()); rows = {r["key"]: r for r in books}
v7 = json.loads((STEPS / "orchestration/combine/portfolios/v7/portfolio.json").read_text())
keys = v7["candidates"]
assert keys == up.candidates(books), "the register's candidates are no longer v7's"
v7w = {b["key"]: b["weight"] for b in v7["books"]}

# --- strict admission: step 5 and step 6 on the candidate's own common record ------------------------------------
answers = {}
for k in keys:
    f = STEPS / "orchestration/common_record" / rows[k]["run"] / f"{rows[k]['id']}.json"
    d = json.loads(f.read_text())
    answers[k] = ((d.get("step5") or {}).get("status"), (d.get("step6") or {}).get("status"))
strict = [k for k in keys if answers[k] == ("confirmed", "profitable enough")]
missing = [k for k in keys if None in answers[k]]

# --- rule 1 once; the pairs' correlations on shared-box days once --------------------------------------------------
cache = pickle.loads(CACHE.read_bytes()) if CACHE.exists() else {}
if "cells" not in cache:
    cache["cells"] = up.cells(rows, keys); CACHE.write_bytes(pickle.dumps(cache))
cells = cache["cells"]
known = cells[cells.regime.notna()]
frames = {}
def frame(k):
    if k not in frames: frames[k] = cb.coin_day_regimes(rows[k], up.COMMON)
    return frames[k]
pairs = cache.setdefault("pairs", {})
def corr(a, b, regimes):
    key = (min(a, b), max(a, b), frozenset(regimes))
    if key not in pairs:
        fa, fb = frame(a), frame(b)
        pairs[key] = (0, np.nan) if fa is None or fb is None else cb.shared_days_correlation(fa, fb, regimes)
    return pairs[key]
def related_at(bar):
    if bar is None: return lambda a, b, regimes: False
    return lambda a, b, regimes: (lambda n, c: n >= cb.MIN_DAYS and c >= bar)(*corr(a, b, regimes))
def select(cands, bar):
    w, boxes, crowd, log = cb.choose([rows[k] for k in cands], known[known.key.isin(set(cands))], related=related_at(bar))
    CACHE.write_bytes(pickle.dumps(cache))
    return w, boxes

# --- risk weights ----------------------------------------------------------------------------------------------------
vol = {}
def own_vol(k):
    if k not in vol:
        d, _ = cb.portfolio({k: 1.0}, rows, up.COMMON); vol[k] = float(d.std())
    return vol[k]
def risk(w):
    inv = {k: 1 / own_vol(k) for k in w}; s = sum(w.values()) / sum(inv.values())
    return {k: x * s for k, x in inv.items()}

# --- per-book coin-days (return, position at the previous close, regime at the previous close, window) --------------
bcd = cache.setdefault("bcd", {})
def book(k):
    if k not in bcd:
        b = A.book_coin_days(rows[k])
        bcd[k] = b[["coin", "day", "w", "ret", "prev_position", "regime"]].reset_index(drop=True)
    return bcd[k]
closes = {}
def hold_ret(coin):
    if coin not in closes: closes[coin] = up.close_to_close(coin)
    return closes[coin]

def stats_of(r):
    s = cb.stats(r); a = up.at_fall(r)
    return {**s, "at20": a["yearly"] if a else None, "scale20": a["scale"] if a else None}

def coverage(w):
    parts = []
    for k, x in w.items():
        b = book(k).copy(); b["wr"] = x * b.ret; b["held"] = b.prev_position.abs() > 1e-9
        parts.append(b[["coin", "day", "w", "wr", "held", "regime"]])
    c = pd.concat(parts)
    cd = c.groupby(["day", "coin"]).agg(wr=("wr", "sum"), held=("held", "any"), w=("w", "first"), regime=("regime", "first"))
    hold = pd.concat({coin: hold_ret(coin) for coin in cd.index.get_level_values("coin").unique()}, names=["coin", "day"]).swaplevel()
    cd["hold"] = hold.reindex(cd.index).to_numpy()
    cd["box"] = cd.regime.fillna("unknown regime")
    whole = cd.wr.groupby(level="day").mean()
    cov = cd[cd.held]
    at_work = cov.wr.groupby(level="day").mean()
    unc = cd[~cd.held]
    out = {"whole_check": stats_of(whole), "covered": stats_of(at_work), "covered_days": int(len(at_work)),
           "coin_days": int(len(cd)), "covered_share": float(cd.held.mean()),
           "uncovered_holding_mean_daily": float(unc.hold.mean()), "covered_holding_mean_daily": float(cov.hold.mean()),
           "uncovered_holding_yearly_simple": float(unc.hold.mean() * 365)}
    box = cd.groupby("box").agg(coin_days=("held", "size"), covered=("held", "mean"))
    box["uncovered_holding_mean_daily"] = unc.groupby("box").hold.mean()
    win = cd.groupby("w").agg(coin_days=("held", "size"), covered=("held", "mean"))
    win["uncovered_holding_mean_daily"] = unc.groupby("w").hold.mean()
    return out, box, win

def run(name, w):
    m = up.measure(w, rows)["this version"]
    p = {"version": name, "books": [{"key": k, "weight": x} for k, x in w.items()], "candidates": keys}
    A.version = lambda v, steps=STEPS, p=p: (p, rows, dict(w))
    a = A.analyse(name, out_dir=OUT / name)
    per = pd.DataFrame(a["periods"])[["window", "year", "return", "sharpe", "calmar", "holding_return", "weak"]]
    falling = per.holding_return < -0.10
    contrib = a["c"].assign(falling=a["c"].w.isin(per.window[falling])).groupby(["group", "falling"]).contribution.sum().unstack(fill_value=0)
    cov, box, win = coverage(w)
    res = {"kept": len(w), "weights_sum": round(sum(w.values()), 3), "max_weight": round(max(w.values()), 3),
           "whole": {**{k: m[k] for k in ("days", "sharpe", "yearly", "worst_fall", "calmar")}, "at20": m[up.AT_FALL]["yearly"],
                     "scale20": m[up.AT_FALL]["scale"]},
           **cov, "weak": [int(x) for x in per.window[per.weak]],
           "falling_windows": int(falling.sum()), "mean_window_return_falling": float(per["return"][falling].mean()),
           "mean_window_return_other": float(per["return"][~falling].mean()),
           "weights": {k: round(x, 4) for k, x in sorted(w.items(), key=lambda t: -t[1])}}
    print(f"{name}: kept {len(w)}, weights {sum(w.values()):.2f}; Sharpe {m['sharpe']:.2f}, yearly {m['yearly']:+.1%}, fall {m['worst_fall']:.1%},"
          f" at 20% {m[up.AT_FALL]['yearly']:+.1%}; covered {cov['covered_share']:.1%}, at work Sharpe {cov['covered']['sharpe']:.2f};"
          f" weak {res['weak']}", flush=True)
    return res, per.assign(variant=name), box.assign(variant=name), win.assign(variant=name), contrib.assign(variant=name)

variants = {}
w_v7, _ = select(keys, cb.RELATED)
assert {k: round(x, 4) for k, x in w_v7.items()} == v7w, "v7 not reproduced"
variants["v7"] = w_v7
variants["A strict"] = select(strict, cb.RELATED)[0]
variants["B1 relaxed-0.8"] = select(keys, 0.8)[0]
variants["B2 relaxed-off"] = select(keys, None)[0]
variants["C1 strict relaxed-0.8"] = select(strict, 0.8)[0]
variants["C2 strict relaxed-off"] = select(strict, None)[0]
results, P, BX, WN, CT = {}, [], [], [], []
for n, w in variants.items():
    r = run(n.split()[0] if n == "v7" else n.replace(" ", "_"), w)
    results[n] = r[0]; P.append(r[1]); BX.append(r[2]); WN.append(r[3]); CT.append(r[4])
best = max(["A strict", "C1 strict relaxed-0.8", "C2 strict relaxed-off"], key=lambda n: results[n]["whole"]["at20"])
for n, w in (("v7 risk", risk(variants["v7"])), (f"{best.split()[0]} risk", risk(variants[best]))):
    r = run(n.replace(" ", "_"), w)
    results[n] = r[0]; P.append(r[1]); BX.append(r[2]); WN.append(r[3]); CT.append(r[4])

P = pd.concat(P); base = P[P.variant == "v7"].set_index("window")["return"]
for n in results:
    vn = n.split()[0] if n == "v7" else n.replace(" ", "_")
    x = P[P.variant == vn].set_index("window")["return"]
    results[n]["windows_beating_v7"] = int((x > base.reindex(x.index) + 1e-12).sum())
    results[n]["windows_equal_v7"] = int((abs(x - base.reindex(x.index)) <= 1e-12).sum())
meta = {"candidates": len(keys), "strict_pass": len(strict), "answers": {f"{a} / {b}": sum(1 for k in keys if answers[k] == (a, b))
        for a, b in sorted(set(answers.values()), key=str)}, "missing_answers": missing,
        "v7_not_strict": [k for k in v7w if k not in strict], "best_strict": best,
        "own_vol": {k: round(v, 5) for k, v in vol.items()}}
(HERE / "results.json").write_text(json.dumps({"meta": meta, "variants": results}, indent=1, default=str))
P.to_csv(HERE / "windows.csv", index=False)
pd.concat(BX).to_csv(HERE / "coverage_box.csv"); pd.concat(WN).to_csv(HERE / "coverage_window.csv")
pd.concat(CT).to_csv(HERE / "contributions_box.csv")
print("done", meta["strict_pass"], "strict;", best, flush=True)
