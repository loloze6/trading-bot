"""Order-free admission (runs/ORDER_FREE_ADMISSION_RUN.md): today's portfolio rules (A) against topic 74's proposal (D:
the pool without "paying alone", related strategies grouped and sharing one place), and each change alone (B: wider
pool; C: groups), on the common records; whole period and the halves (windows 1-18, 19-32).

  /home/user/venv/bin/python runs/order_free_admission/measure.py [VERSION]      (default v24)

Reads finished common records only (25 portfolio coins); writes in this folder; nothing in portfolios/.
Why this cannot leak: it reads finished records after the fact to measure a rule; the rules read no result beyond
step 5's answer on the common record, the t of a book's return in each box and the correlation of rule 4, alike in the
four portfolios; nothing is chosen on a half.
"""
import json, sys, time
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
STEPS = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, boxes as bx, analyse_portfolio as A  # noqa: E402

FIRST = 18
books = json.loads((cb.REG / "books.json").read_text()); rows = {r["key"]: r for r in books}

_cr = {}
_coin_returns = cb.coin_returns
def coin_returns_cached(r, records=""):
    k = (r["key"], records)
    if k not in _cr:
        _cr[k] = _coin_returns(r, records)
    return _cr[k]
cb.coin_returns = coin_returns_cached


def related_fn():
    """Rule 4's test (cb.related_on's, same numbers), each book's coin-days read once, each (book, regimes) series once."""
    frames, series, pairs = {}, {}, {}
    def s(k, regimes):
        if (k, regimes) not in series:
            if k not in frames:
                frames[k] = cb.coin_day_regimes(rows[k], up.COMMON, bx.DATA)
            f = frames[k]
            series[(k, regimes)] = None if f is None else f[f.regime.isin(set(regimes))].ret.groupby(level="day").mean()
        return series[(k, regimes)]
    def related(a, b, regimes):
        regimes = frozenset(regimes); key = (min(a, b), max(a, b), regimes)
        if key not in pairs:
            sa, sb = s(a, regimes), s(b, regimes)
            if sa is None or sb is None:
                pairs[key] = False
            else:
                j = pd.concat([sa, sb], axis=1, join="inner").dropna()
                c = abs(j.corr().iloc[0, 1]) if len(j) > 2 else np.nan
                pairs[key] = bool(len(j) >= cb.MIN_DAYS and c >= cb.RELATED)
        return pairs[key]
    return related


def choose(keys, cells, related, wide_pool, groups):
    """cb.choose's rules 2, 4, 5, with the two changes as switches: `wide_pool` admits any kind (not only `paying`);
    `groups` replaces brief order by groups of related strategies (linked when they share a box and are related
    there; connected sets), rule 5 counting a group as one strategy and splitting its weight equally among its
    members. Both off: cb.choose."""
    inbox = cells[cells.in_boxes]
    boxes = cb.boxes_of(cells)
    losing = set(inbox[inbox["t"].astype(float) <= cb.LOSING_T].key)
    adm, log = [], []
    for k in keys:
        if not wide_pool and rows[k]["kind"] != "paying":
            continue
        if k not in boxes:
            log.append(("no box", k))
        elif cb.common_step5(rows[k]) != "confirmed":
            log.append(("step 5 on the common record", k))
        elif k in losing:
            log.append(("losing box", k))
        else:
            adm.append(k)
    adm.sort(key=lambda k: (rows[k].get("made_utc", ""), k))
    if groups == "none":                                  # rule 4 dropped: every admitted strategy its own place
        w, _ = cb.rule5({k: boxes[k] for k in adm})
        return w, {k: [k] for k in adm}, log
    if not groups:
        chosen = []
        for k in adm:
            clash = next((o for o in chosen if (sh := set(boxes[o]) & set(boxes[k])) and related(o, k, {p for p, _ in sh})), None)
            (log.append(("related, found later", k)) if clash else chosen.append(k))
        w, _ = cb.rule5({k: boxes[k] for k in chosen})
        return w, {k: [k] for k in chosen}, log
    parent = {k: k for k in adm}
    def root(k):
        while parent[k] != k:
            parent[k] = parent[parent[k]]; k = parent[k]
        return k
    for i, a in enumerate(adm):
        for b in adm[i + 1:]:
            sh = set(boxes[a]) & set(boxes[b])
            if sh and root(a) != root(b) and related(a, b, {p for p, _ in sh}):
                parent[root(b)] = root(a)
    G = {}
    for k in adm:
        G.setdefault(root(k), []).append(k)
    gw, _ = cb.rule5({g: sorted({x for k in m for x in boxes[k]}) for g, m in G.items()})
    w = {k: gw[g] / len(m) for g, m in G.items() for k in m}
    return w, {min(m): sorted(m) for m in G.values()}, log


_wd = {}
def day_window(keys):
    for k in keys:
        if k not in _wd:
            b = A.book_coin_days(rows[k]); _wd[k] = b[["day", "w"]].drop_duplicates("day").set_index("day").w
    return pd.concat([_wd[k] for k in keys]).groupby(level=0).first()


def half(d, wd, part):
    w = wd.reindex(d.index)
    return d[w <= FIRST] if part == "first" else d[w > FIRST] if part == "second" else d


def summary(d):
    s = cb.stats(d); a = up.at_fall(d)
    return {**s, "at_20pct": a["yearly"] if a else None, "scale": a["scale"] if a else None}


def by_window(d, wd):
    a = up.at_fall(d)
    return (1 + d * a["scale"]).groupby(wd.reindex(d.index).to_numpy()).prod() - 1


def against(d0, d1, wd, part):
    a, b = half(d0, wd, part), half(d1, wd, part)
    ea, eb = by_window(a, wd), by_window(b, wd)
    j = ea.index.intersection(eb.index); n = len(j); beat = int((eb[j] > ea[j] + 1e-12).sum())
    return {"windows": n, "beats A in": beat, "luck": round(float(binom.sf(beat - 1, n, 0.5)), 3) if n else None}


def short(k):
    return k.split("__", 1)[1][:52]


def run(v):
    t0 = time.time()
    p = json.loads((up.PORTFOLIOS / v / "portfolio.json").read_text())
    pool_a = list(p["candidates"])
    extra = sorted(r["key"] for r in books if r.get("kind") == "confirmed" and up.has_common_record(r))
    pool_b = pool_a + [k for k in extra if k not in set(pool_a)]
    C = up.cells(rows, pool_b); C = C[C.regime.notna()]
    related = related_fn()
    res, port, held = {"version": v, "pool A and C": len(pool_a), "pool B and D": len(pool_b)}, {}, set()
    for name, wide, grp in (("A today", False, False), ("B wider pool", True, False), ("C groups", False, True), ("D proposal", True, True),
                           ("E paying, no rule 4", False, "none"), ("F wider pool, no rule 4", True, "none")):
        keys = pool_b if wide else pool_a
        w, G, log = choose(keys, C[C.key.isin(set(keys))], related, wide, grp)
        d, over = cb.portfolio(w, rows, up.COMMON)
        port[name] = d; held |= set(w)
        res[name] = {"books": len(w), "groups": len(G), "largest groups": sorted((len(m) for m in G.values()), reverse=True)[:5],
                     "left out": {r: sum(1 for x, _ in log if x == r) for r in sorted({x for x, _ in log})},
                     "weights": {short(k): round(x, 4) for k, x in sorted(w.items(), key=lambda kv: -kv[1])},
                     "groups of 2 or more": [[short(k) for k in m] for m in G.values() if len(m) > 1], "overlap_share": round(over, 4)}
        if name == "A today":
            stored = {b["key"]: b["weight"] for b in p["books"]}
            res["proof: A rebuilt = the version"] = bool(set(w) == set(stored) and all(abs(w[k] - stored[k]) < 1e-3 for k in w))
        print(name, len(w), "books", round(time.time() - t0), "s", flush=True)
    wd = day_window(sorted(held))
    for name, d in port.items():
        res[name]["measures"] = {part: summary(half(d, wd, part)) for part in ("whole", "first", "second")}
        if name != "A today":
            res[name]["against A"] = {part: against(port["A today"], d, wd, part) for part in ("whole", "first", "second")}
    res["seconds"] = round(time.time() - t0)
    (OUT / f"result_{v}.json").write_text(json.dumps(res, indent=1, default=str))
    for name in port:
        m = res[name]["measures"]
        line = " | ".join(f"{part}: Sharpe {m[part]['sharpe']}, at 20 % {m[part]['at_20pct']:+.1%}" for part in m)
        vs = "" if name == "A today" else " || vs A: " + "; ".join(f"{part} {x['beats A in']}/{x['windows']} (luck {x['luck']})" for part, x in res[name]["against A"].items())
        print(f"{name}: {res[name]['books']} books, {res[name]['groups']} groups | {line}{vs}")


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "v24")
