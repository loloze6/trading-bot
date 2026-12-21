"""The measuring frame of the night's portfolio-creation session (runs/NIGHT_20261217_PORTFOLIO_CREATION_RUN.md).

One place for: each candidate's common record read once per coin-day (cached), combine's rules 1, 2 (its t per box)
and 4 read on a CHOSEN SET OF WINDOWS (windows 1-18 for a fair test), rule 5, rule 6 (the portfolio's daily return),
and the judge (whole period, windows 1-18, windows 19-32; each portfolio at its own 20 %-fall scale; windows beaten;
luck by a coin toss).

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/frame.py --build-cache     (once, about 5 min)
  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/frame.py --proof           (today's rules = v24)

Reads finished common records only (the 25 portfolio coins, `04_backtest/<run>/common/`); never a final-coins record.
Writes its cache in the session's scratchpad (not committed) and nothing in orchestration/combine/.
Why this cannot leak: it reads finished records after the fact to measure a rule. Every rule input a caller reads
through `cells(..., windows)` and `related(..., windows)` uses only the coin-days of those windows; the portfolio's
daily return at day d is the weighted sum of returns earned from the close of d-1 to the close of d by positions
decided at or before the close of d-1 (the backtest's own records). The inputs still read on the whole record are named
by each caller: the register's kind (`paying`: step 6 on the book's own research run) and step 5's answer on the
common record.
"""
import hashlib, json, os, pickle, sys, time
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper", "common"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, boxes as bx  # noqa: E402
from lib import coin_days  # noqa: E402

CACHE = Path(os.environ.get("PC_CACHE", "/tmp/claude-0/s/127807144334/scratchpad/pc_cache"))
FIRST = 18                                   # windows 1-18 (2016-2021) / 19-32 (2022-2026), as 2026-12-04
W_FIRST, W_SECOND, W_ALL = frozenset(range(1, 19)), frozenset(range(19, 33)), frozenset(range(1, 33))
BOOKS = json.loads((cb.REG / "books.json").read_text())
ROWS = {r["key"]: r for r in BOOKS}


def pool(kinds=("paying",)):
    """The register books of these kinds with a common record, by key."""
    return sorted(r["key"] for r in BOOKS if r.get("kind") in kinds and up.has_common_record(r))


def _path(k):
    return CACHE / (hashlib.md5(k.encode()).hexdigest()[:16] + ".pkl")


def _build(k):
    """One book's common record per coin-day: window number, value, position at the close, the regime at the close
    (boxes.day_regimes: the one reader), the return earned to this close (ret) and from this close (next_ret)."""
    r = ROWS[k]; rec = up.record_dir(r)
    b = coin_days(rec)
    if b is None:
        return None
    b["regime"] = bx.day_regimes(b, rec, bx.DATA)
    g = b.groupby(["coin", "window"])
    b["ret"] = g.value.pct_change()
    b["next_ret"] = g.value.shift(-1) / b.value - 1
    b["prev_position"] = g.position.shift(1)
    b["prev_regime"] = g.regime.shift(1)
    b["w"] = b.window.str[1:].astype(int)
    return b[["day", "coin", "w", "position", "prev_position", "regime", "prev_regime", "ret", "next_ret"]].reset_index(drop=True)


def build_one(k):
    f = _path(k)
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        pickle.dump(_build(k), open(f, "wb"))
    return k


_mem = {}
def frame(k):
    if k not in _mem:
        f = _path(k)
        if not f.exists():
            build_one(k)
        _mem[k] = pickle.load(open(f, "rb"))
    return _mem[k]


# ---- rule 1 and rule 2's box evidence, on a set of windows (boxes.read_book's numbers) ----
def read_book(k, windows=W_ALL):
    b = frame(k)
    if b is None:
        return None
    b = b[b.w.isin(windows)]
    known = b[b.regime.notna()]
    held = known[known.position.abs() > 1e-9]
    side = np.where(held.position > 0, "long", "short")
    out = {}
    for p, s in bx.BOXES:
        m = (held.regime.to_numpy() == p) & (side == s)
        x = held.next_ret[m]
        out[(p, s)] = {"presence": m.sum() / len(held) if len(held) else 0.0,
                       "return": x.mean() if len(x) else None, "t": bx.t_of(x), "days": int(m.sum())}
    return {"boxes": [k2 for k2, v in out.items() if v["presence"] >= bx.PLACE], "cells": out, "days_held": len(held)}


_rb = {}
def boxes_and_losing(keys, windows=W_ALL):
    """{key: [boxes]} (rule 1) and the set shown to lose in a box (rule 2, t <= -2), read on `windows`."""
    boxes, losing = {}, set()
    for k in keys:
        if (k, windows) not in _rb:
            _rb[(k, windows)] = read_book(k, windows)
        res = _rb[(k, windows)]
        if res is None or not res["boxes"]:
            continue
        boxes[k] = res["boxes"]
        if any((t := res["cells"][bb]["t"]) is not None and t <= cb.LOSING_T for bb in res["boxes"]):
            losing.add(k)
    return boxes, losing


# ---- rule 4's measure on a set of windows ----
_ser, _pair = {}, {}
def series(k, regimes, windows=W_ALL):
    key = (k, regimes, windows)
    if key not in _ser:
        b = frame(k)
        b = b[b.w.isin(windows) & b.ret.notna()]
        b = b[~b.set_index(["day", "coin"]).index.duplicated()]
        _ser[key] = b[b.regime.isin(set(regimes))].groupby("day").ret.mean()
    return _ser[key]


def corr_days(a, b, regimes, windows=W_ALL):
    regimes = frozenset(regimes); key = (min(a, b), max(a, b), regimes, windows)
    if key not in _pair:
        j = pd.concat([series(a, regimes, windows), series(b, regimes, windows)], axis=1, join="inner").dropna()
        _pair[key] = (len(j), abs(j.corr().iloc[0, 1]) if len(j) > 2 else np.nan)
    return _pair[key]


def related(a, b, regimes, windows=W_ALL):
    n, c = corr_days(a, b, regimes, windows)
    return bool(n >= cb.MIN_DAYS and c >= cb.RELATED)


def clear():
    """Forget the per-window caches (boxes, series, pairs): a walk-forward step reads a new set of windows each time."""
    _rb.clear(); _ser.clear(); _pair.clear()


def step5(k):
    return cb.common_step5(ROWS[k])


def admitted(keys, windows=W_ALL, kinds=("paying",)):
    """Rule 2 (with rule 1's boxes): kind, step 5 confirmed on the common record (whole record), not shown to lose in a
    box (read on `windows`). Returns (admitted keys in brief order, boxes)."""
    boxes, losing = boxes_and_losing(keys, windows)
    adm = [k for k in keys if ROWS[k].get("kind") in kinds and k in boxes and step5(k) == "confirmed" and k not in losing]
    adm.sort(key=lambda k: (ROWS[k].get("made_utc", ""), k))
    return adm, boxes


def today(keys, windows=W_ALL, order=None, kinds=("paying",)):
    """Combine's rules 1, 2, 4, 5 with their inputs read on `windows` (step 5's answer and the kind: whole record).
    `order`: a list giving the order rule 4 takes them in (default brief order). Returns weights, boxes."""
    adm, boxes = admitted(keys, windows, kinds)
    if order is not None:
        pos = {k: i for i, k in enumerate(order)}
        adm = sorted(adm, key=lambda k: pos[k])
    chosen = []
    for k in adm:
        if not any((sh := set(boxes[o]) & set(boxes[k])) and related(o, k, {p for p, _ in sh}, windows) for o in chosen):
            chosen.append(k)
    w, _ = cb.rule5({k: boxes[k] for k in chosen})
    return w, {k: boxes[k] for k in chosen}


# ---- rule 6 and the judge ----
_ret = {}
def coin_ret(k):
    if k not in _ret:
        b = frame(k)
        b = b[b.ret.notna()]
        b = b[~b.set_index(["day", "coin"]).index.duplicated()]
        _ret[k] = b.set_index(["day", "coin"]).ret
    return _ret[k]


def portfolio(weights):
    """Rule 6: coin by coin the weighted sum of the books' returns, then the mean over the coins of that day."""
    R = pd.concat([coin_ret(k).rename(k) * w for k, w in weights.items() if w], axis=1)
    return R.sum(axis=1, min_count=1).dropna().groupby(level="day").mean().dropna()


_dw = None
def day_window():
    """Each day's window number (the same for every record: the windows of research_2016.json)."""
    global _dw
    if _dw is None:
        parts = [frame(k)[["day", "w"]].drop_duplicates("day") for k in pool(("paying", "confirmed"))[:400] if frame(k) is not None]
        _dw = pd.concat(parts).drop_duplicates("day").set_index("day").w.sort_index()
    return _dw


def part(d, which):
    w = day_window().reindex(d.index)
    return d[w <= FIRST] if which == "first" else d[w > FIRST] if which == "second" else d


def summary(d):
    s = cb.stats(d); a = up.at_fall(d)
    return {"sharpe": s["sharpe"], "yearly": s["yearly"], "worst_fall": s["worst_fall"],
            "at_20": a["yearly"] if a else None, "scale": a["scale"] if a else None, "days": s["days"]}


def by_window(d):
    a = up.at_fall(d)
    return (1 + d * a["scale"]).groupby(day_window().reindex(d.index).to_numpy()).prod() - 1


def against(base, d, which):
    """Windows of `which` where d (at its own 20 %-fall scale on that part) beats base (at its own), and the luck."""
    ea, eb = by_window(part(base, which)), by_window(part(d, which))
    j = ea.index.intersection(eb.index); n = len(j); beat = int((eb[j] > ea[j] + 1e-12).sum())
    return beat, n, (round(float(binom.sf(beat - 1, n, 0.5)), 3) if n else None)


def judge(d, base=None):
    out = {w: summary(part(d, w)) for w in ("whole", "first", "second")}
    if base is not None:
        out["beats"] = {w: against(base, d, w) for w in ("whole", "first", "second")}
    return out


def line(name, j, n_books=None):
    s = " | ".join(f"{w}: S {j[w]['sharpe']:.2f}, {j[w]['at_20']:+.1%}" for w in ("whole", "first", "second"))
    b = "" if "beats" not in j else "  beats base: " + ", ".join(f"{w} {x[0]}/{x[1]} (luck {x[2]})" for w, x in j["beats"].items())
    return f"{name}{'' if n_books is None else f' [{n_books}]'}: {s}{b}"


def short(k):
    return k.split("__", 1)[1][:48]


if __name__ == "__main__":
    import argparse
    from concurrent.futures import ProcessPoolExecutor
    a = argparse.ArgumentParser(); a.add_argument("--build-cache", action="store_true"); a.add_argument("--proof", action="store_true")
    args = a.parse_args()
    if args.build_cache:
        keys = pool(("paying", "confirmed")); t0 = time.time()
        with ProcessPoolExecutor(4) as ex:
            for i, k in enumerate(ex.map(build_one, keys, chunksize=4)):
                if i % 25 == 0:
                    print(i, len(keys), round(time.time() - t0), "s", flush=True)
        print("cache built", len(keys), round(time.time() - t0), "s")
    if args.proof:
        p = json.loads((up.PORTFOLIOS / "v24" / "portfolio.json").read_text())
        w, _ = today(list(p["candidates"]))
        stored = {b["key"]: b["weight"] for b in p["books"]}
        ok = set(w) == set(stored) and all(abs(w[k] - stored[k]) < 1e-3 for k in w)
        print("proof: today's rules on all windows = v24:", ok, len(w))
        print(line("v24 rebuilt", judge(portfolio(w)), len(w)))
