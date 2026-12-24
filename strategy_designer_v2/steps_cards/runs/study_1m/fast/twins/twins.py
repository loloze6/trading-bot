"""Direction 9, twins: when two coins that move together part, does the gap close, and does it pay after four trades?
  cd runs/study_1m/fast;  TWINS_CACHE=DIR VENV_PYTHON -W ignore twins/twins.py test | base | exits      (DIR/hourly_*.pkl: fetch_hourly.py)

THE RULE, written before any result (2026-12-24):
- Learning time: the 12 months (or 3) before a renewal date. Renewal: 1 January and 1 July (or the 1st of each month). The pairs then trade until the next one.
- GAP of a pair = log(price A / price B), put to 0 on the renewal date. (Gatev: the difference of two prices put to 1. In logs here, because coins are multiplied by 10
  in a year and the raw difference would then measure only the size of the rise.)
- Which pairs: on daily closes of the learning time, gap put to 0 at its start; distance = root of its mean square. The closest tenth of all pairs, at least 5, at most 20.
- SWING = standard deviation of the learning time's gap.
- In: the gap at a bar's close is 2 swings or more from 0: sell the dear one, buy the cheap one, equal money. Out: the gap is back to 0 or past it; or the renewal date;
  or a coin stops trading (out at its last price). A pair can go in again.
- Each coin side is 1/20 of the slots; size never depends on the result.
Lists: "ours" = fast.panel's 25 coins, alive today: FLATTERED. "wide" = Binance spot, at each renewal the 50 coins most traded in the last 30 days of the learning time, dead ones in.
A coin needs a price on 95 % of the learning time's days, its first day included.
VARIANTS, first batch, 12: acting every 1d, 4h, 1h x learning/trading 12/6 or 3/1 months x ours or wide.
Second batch, 10, at 4h whatever the first gives: out also at 4 swings (stop, the pair then rests until the next renewal) or after 7 days (time limit; same rest until the gap has
been back to 0), x 12/6, 3/1 x ours, wide = 8; only pairs of one category (ours) x 12/6, 3/1 = 2.
THE BAR (22 variants, up to 30): t 2.9 after costs in fast.py, still earning one bar late, Sharpe above 0 in 3 of the years 2018 to 2021. "wide" decides; "ours" alone passes nothing.
Beside each: every PAIR trade with four sides of cost (38 bps of one side's money), units held and not rebalanced; share that came back to 0, share that never did.
Reference, not a variant: the same rule on ALL pairs of the list: if the closest pairs do no better, being twins is worth nothing.
EXPECTED: most gaps close, a few never do and take the gain; 1h and 4h no better than 1d. WRONG if: the average pair trade earns under 38 bps before costs.
Why this can't leak: pairs, swing and the list come from days strictly before the renewal date; the gap at a bar uses closes to that bar; the position earns from the next bar;
`test` cuts the prices at a date and finds the same positions before it. Nothing after 2021-12-31 is on disk (wide) or loaded (ours)."""
import json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import fast
CACHE = Path(os.environ.get("TWINS_CACHE", "/root/twins_cache")); SLOTS, SIDE = 20, 9.5e-4
CAT = {c: k for k, v in fast.cs.cn.CATEGORIES.items() for c in v}

def ours(): return fast.panel("1h")["close"], None
def wide():
    u, b = (pd.read_pickle(CACHE / f"hourly_{q}.pkl") for q in ("USDT", "BTC")); btc = u["close"]["BTC"].ffill(); i = u["close"].index.union(b["close"].index); i = i[i >= u["close"]["BTC"].first_valid_index()]
    C, V = {}, {}
    for c in sorted(set(u["close"]) | set(b["close"])):
        x = u["close"][c].reindex(i) if c in u["close"] else pd.Series(np.nan, i); y = b["close"][c].reindex(i) * btc.reindex(i) if c in b["close"] and c != "BTC" else pd.Series(np.nan, i)
        s = x.first_valid_index(); C[c] = x.where(i >= s) if s is not None and y.first_valid_index() is None else y if s is None else y.where(i < s, x)
        vx = u["value"][c].reindex(i).fillna(0) if c in u["value"] else 0; vy = b["value"][c].reindex(i).fillna(0) * btc.reindex(i) if c in b["value"] and c != "BTC" else 0; V[c] = vx + vy
    return split(pd.DataFrame(C).astype(float), pd.DataFrame(V).astype(float))
def split(C, V):
    """A coin exchanged for a new one (1 new for 100 old...) is two coins: cut where the price is multiplied or divided by 4 or more after its first 30 days, ACROSS A PAUSE of 24 hours or more (all 7 to 2021 follow 96 hours or more). Without a pause it is a real collapse or rise, and counts. A repair of the data, not a signal."""
    said = []
    for c in list(C):
        x = C[c].dropna(); j = np.log(x).diff().abs(); j = j[(j > np.log(4)) & (np.arange(len(x)) > 720) & (x.index.to_series().diff() >= pd.Timedelta('24h'))]
        for k, t in enumerate(j.index):
            said.append(f"{c} {t} x{x[t] / x.shift(1)[t]:.3g}"); n = f"{c}_{k + 2}"; old = c if k == 0 else f"{c}_{k + 1}"
            C[n], V[n] = C[old].where(C.index >= t), V[old].where(V.index >= t); C[old], V[old] = C[old].where(C.index < t), V[old].where(V.index < t)
    if said: print("cut in two:", said)
    return C, V

def renewals(C, form, trade):
    a = pd.Timestamp(C.index[0]).normalize() + pd.DateOffset(months=form); q = pd.date_range(a, C.index[-1], freq="MS"); return [d for d in q if (d.month - 1) % trade == 0]
def pairs_at(D, V, T, form, every=False, same=False):
    a = T - pd.DateOffset(months=form); L = D[(D.index >= a) & (D.index < T)]; L = L.loc[:, (L.notna().mean() >= .95) & L.iloc[0].notna() & L.iloc[-1].notna()]
    if V is not None: v = V[(V.index >= T - pd.Timedelta("30D")) & (V.index < T)][list(L)].sum(); L = L[v.nlargest(50).index]
    X = np.log(L.ffill()).to_numpy(); X = X - X[0]; n = X.shape[1]; i, j = np.triu_indices(n, 1)
    if n < 2: return [], n
    g = X[:, i] - X[:, j]; dist = np.sqrt((g ** 2).mean(axis=0)); sw = g.std(axis=0, ddof=1); cols = list(L); ok = sw > 0
    if same: ok &= np.array([CAT[cols[p]] == CAT[cols[q]] for p, q in zip(i, j)])
    o = [k for k in np.argsort(dist, kind="stable") if ok[k]]; m = len(o) if every else min(20, max(5, round(.1 * len(o))))
    return [(cols[i[k]], cols[j[k]], sw[k]) for k in o[:m]], n

def book(C, V, bar, form, trade, enter=2., stop=None, limit=None, every=False, same=False, want_pos=True):
    D = C.resample("D").last(); Vd = V.resample("D").sum() if V is not None else None; P = C if bar == "1h" else C.resample(bar).last(); last = {c: P[c].last_valid_index() for c in P}; end = P.index[-1]
    F = P.ffill(); idx = P.index; col = {c: k for k, c in enumerate(P)}; pos = np.zeros(P.shape) if want_pos else None; T, info = [], []; R = renewals(C, form, trade); lim = int(limit * 24 / fast.H[bar]) if limit else None
    for t0, t1 in zip(R, R[1:] + [end + pd.Timedelta("1D")]):
        ps, n = pairs_at(D, Vd, t0, form, every, same); info.append((str(t0.date()), n, len(ps))); s = idx.searchsorted(t0); e = min(idx.searchsorted(t1), len(idx))
        base = max(s - 1, 0)      # the last close before the renewal: gap 0
        for a, b, sw in ps:
            dead = min(last[a], last[b]); z = min(e, idx.searchsorted(dead) + 1); died = z < e
            if z - base < 3: continue       # a coin gone at the renewal: no trade
            x = np.log(F[a].to_numpy()[base:z]); y = np.log(F[b].to_numpy()[base:z]); g = (x - x[0]) - (y - y[0]); u = g / sw; k, N, rest = 1, len(g), False
            while k < N - 1:
                if rest is True: break
                hit = np.nonzero(np.abs(u[k:N - 1]) >= enter)[0]
                if not len(hit): break
                i = k + hit[0]; way = -np.sign(u[i]); back = np.nonzero(u[i + 1:] * way >= 0)[0]; o = i + 1 + back[0] if len(back) else N - 1; why = "back" if len(back) else "coin gone" if died else "never back"; nxt = o
                if stop: h = np.nonzero(-u[i + 1:o] * way >= stop)[0]; (o, why, rest) = (i + 1 + h[0], "stop", True) if len(h) else (o, why, rest)
                if lim and o - i > lim: nxt = o if len(back) else N; o, why = i + lim, "time"
                if pos is not None: pos[base + i:base + o, col[a]] += way / SLOTS; pos[base + i:base + o, col[b]] -= way / SLOTS
                f = lambda p, q: way * ((np.exp(x[q] - x[p]) - 1) - (np.exp(y[q] - y[p]) - 1)); late = min(o + 1, N - 1)
                T.append((t0, a, b, idx[base + i], idx[base + o], why, f(i, o), f(min(i + 1, N - 1), late), float((-u[i:o + 1] * way).max()), sw)); k = nxt if nxt > i else i + 1
    T = pd.DataFrame(T, columns="renewal a b in out why gain late worst swing".split()); return (pd.DataFrame(pos, idx, P.columns) if want_pos else None), T, info, P

def table(T):
    if not len(T): return {}
    n = T.gain - 4 * SIDE; w = n > 0; days = (T.out - T["in"]).dt.total_seconds() / 86400
    out = {"pair trades": len(T), "gain before costs, bps of one side": round(1e4 * T.gain.mean()), "after four sides (38)": round(1e4 * n.mean()), "one bar late, after": round(1e4 * (T.late - 4 * SIDE).mean()), "middle trade, after": round(1e4 * n.median()), "won, of 100": round(100 * w.mean()), "average win / loss": round(float(n[w].mean() / -n[~w].mean()), 2) if w.any() and (~w).any() else None, "days held, middle": round(float(days.median()), 1)}
    out["how it ended: of 100, average after costs bps"] = {k: [round(100 * len(g) / len(T)), round(1e4 * (g.gain.mean() - 4 * SIDE))] for k, g in T.groupby("why")}
    return out
def score(name, C, V, **k):
    pos, T, info, P = book(C, V, **k); used = [c for c in pos if pos[c].abs().sum() > 0]; bar = k["bar"]
    a = max(P.index[0], pd.Timestamp(info[0][0])); X = P[used][a:]; live = X.ffill().notna() & X[::-1].ffill()[::-1].notna(); n = live.sum(axis=1)
    px = fast.panel_from(X, bar); j = fast.judge(pos[used][a:].mul(n / len(used), axis=0), px, name, save=False, verbose=False)       # the money of a pair stays the same as coins are listed
    d, l = j["as decided"], j.get("1 bar late", {}); r = {"name": name, "sharpe": d["sharpe"], "t": d["t"], "one bar late": l.get("sharpe"), "before costs": d["sharpe before costs"], "double cost": d["at double cost, sharpe"], "by year": d["sharpe by year"], "maker, ONLY IF FILLED": d["at the maker cost, ONLY IF FILLED"], "beside the bot": d.get("beside the bot"), "pairs": table(T), "renewals": len(info), "coins at a renewal": [info[0][1], info[-1][1]]}
    print(name, "| Sharpe", r["sharpe"], "t", r["t"], "late", r["one bar late"], "gross", r["before costs"], "x2", r["double cost"], r["by year"], "\n   ", json.dumps(r["pairs"]), flush=True); return r, T
def go(jobs, out):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, jobs))
    (HERE / f"{out}.json").write_text(json.dumps(R, indent=1) + "\n")
def one(j):
    name, lst, k = j; C, V = data(lst)
    if k.get("every"): _, T, info, _ = book(C, V, want_pos=False, **k); r = {"name": name, "pairs": table(T)}; print(name, json.dumps(r["pairs"]), flush=True); return r
    return score(name, C, V, **k)[0]
_D = {}
def data(l):
    if l not in _D: _D[l] = {"ours": ours, "wide": wide}[l]()
    return _D[l]

if __name__ == "__main__":
    cmd = sys.argv[1]; R = {"12/6": (12, 6), "3/1": (3, 1)}
    if cmd == "base":
        go([(f"{l} {b} {r}", l, dict(bar=b, form=f, trade=t)) for l in ("ours", "wide") for r, (f, t) in R.items() for b in ("1d", "4h", "1h")] + [(f"ALL PAIRS {l} 4h {r}", l, dict(bar="4h", form=f, trade=t, every=True)) for l in ("ours", "wide") for r, (f, t) in R.items()], "base")
    if cmd == "exits":
        go([(f"{l} 4h {r} {n}", l, dict(bar="4h", form=f, trade=t, **x)) for l in ("ours", "wide") for r, (f, t) in R.items() for n, x in (("stop 4", {"stop": 4.}), ("7 days", {"limit": 7}))] + [(f"ours 4h {r} same kind", "ours", dict(bar="4h", form=f, trade=t, same=True)) for r, (f, t) in R.items()], "exits")
    if cmd == "test":
        rng = np.random.default_rng(1); i = pd.date_range("2018-01-01", "2021-06-30 23:00", freq="h"); N = len(i); m = np.cumsum(rng.normal(0, .005, N))
        def ou(s): e = np.zeros(N); z = rng.normal(0, s, N); [e.__setitem__(k, .99 * e[k - 1] + z[k]) for k in range(1, N)]; return e
        A = pd.DataFrame({f"C{k}": np.exp(m + ou(.004)) for k in range(12)}, i); B = pd.DataFrame({f"C{k}": np.exp(m + np.cumsum(rng.normal(0, .004, N))) for k in range(12)}, i)
        g = {n: table(book(X, None, "4h", 3, 1)[1]) for n, X in (("gaps that always close", A), ("gaps that are pure chance", B))}
        for n, x in g.items(): print(n, json.dumps(x))
        assert g["gaps that always close"]["after four sides (38)"] > 0
        for l in ("ours", "wide"):
            C, V = data(l); cut = pd.Timestamp("2020-03-17 11:00"); k = dict(bar="4h", form=3, trade=1); p = book(C, V, **k)[0]; q = book(C[:cut], V[:cut] if V is not None else None, **k)[0]
            z = pd.Timestamp("2020-03-17 04:00"); d = (p[:z] - q[:z].reindex(columns=p.columns)).abs().max().max(); print(l, "coins", C.shape[1], "| positions before the cut, largest difference", d); assert d < 1e-9
