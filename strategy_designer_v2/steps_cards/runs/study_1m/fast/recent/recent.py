"""Direction 15: which of the simple families already written work in 2022-24, and is what worked to 2021 any guide? Written and committed BEFORE any result (2026-12-24).
  VENV_PYTHON -W ignore recent/recent.py list | test | run | shuffle | table         (first: recent/fetch.py; ~/binance_15m for `test`)
RULE 18 (BRIEFS.md) and its exception (../../STUDY_1M_RUN.md): chosen on 2022-01-01 to 2024-12-31; NOTHING from 2025 on is on disk here, loaded or shown (asserted).
THE LIST: the other directions' own functions, imported unchanged, no setting touched, no new idea. 433 variants (list prints them and stops if the count differs):
  patterns 4   beliefs.py, 71 beliefs x scales, both ways = 142. Left out: those with too few cases to tell (months, may, christmas, friday13, halving, head and shoulders at 1 day) and `news` (its dates stop in 2021)
  shapes 4     shapes.py 9, shapes2.py 4, shapes4.py 2 = 15
  scales 1     patterns.py at 1h (10) and 4h (8), plain and `large` = 36; together.py 19; clocks.py `lift`, long only and against the average coin = 2. Left out: a pattern at its own scale (1 day; 4 h for
               heavy_breakout and heavy_up_rising), confirmed by the campaign on all years, 2022-24 included; 15 minutes (nothing left there after costs at any test)
  hours        faster.py's 9 hourly rules, both ways = 18
  coins        cross_section.py's rev1, rev3, calm28, vol28 = 4. Left out: the 28-day ranking and its variants (rule 18)
  events 6     its bets 11 to 20: central bank, inflation, jobs, monthly and weekly expiry, before and after = 10 (hourly bars: out at the last full hour before the announcement)
  premium 7    wave1.py 44, wave2.py 13, wave4.py 10 = 67
  size 8       sign.py B 12 and sign2.py `smooth` = 13; breaks.py 54 and states.py 22 on minutes = 76. Left out: falls.py (a purchase of falls, near the waiting orders whose years are known)
  twins 9      twins.py 22, big_gap.py 3, moving_gap.py 6 = 31. Left out: opening.py (broken by its checker)
PRICES: Binance spot, hourly, one series from 2017-08 to 2024-12 (24 of the 25 coins, each 90 days after its first bar), signals and gains alike; so the two eras differ by the days, not by the source.
  Premium's reference is Kraken's SPOT close all along, as its final_us.py says. Breaks and states: Binance minutes from 2020-09. Twins `wide`: every USDT pair from 2020-12.
  Costs 9.5 bps a side and funding, by fast.run; breaks and states by their own simulator.
THE BAR (up to 1,000 variants): in 2022-24 t of 3.9 after costs, Sharpe above 0 one bar late (minutes: one hour), each of the 3 years above 0. A pass is then asked, before anything is said of it: the same
  positions on Kraken's MARK price from 2022-04 and the same rule on the 25 coins most traded at the time, Sharpe 0.5 or more and above 0 one bar late on each; neighbours; double cost; and whether it held to 2021.
HOW MANY WOULD PASS BY LUCK (`shuffle`): every position is kept on its day; the prices' days are dealt again in blocks of 20 (the same deal for all variants and coins, 1,000 deals), so each rule trades days that
  are not its own. Shown: how many variants pass, how often at least one does, and the t that only 5 deals in 100 reach: the honest bar of this list. (Not breaks and states: only their days of gain are kept.)
ARE THE OLD YEARS A GUIDE? Over the list, one way of each pair only (the opposite is its mirror): rank correlation of t to 2021 (2017-11-15 on) and t in 2022-24, (1) after costs, (2) before costs, (3) before costs and without
  the market's own move. (1) is flattered: a rule that trades much loses in both eras by its cost alone; (3) is the honest one. Beside each: the same link when the new days are dealt at random (1,000), and by
  family. And as a person would use it: of the fifth best to 2021 by (1), how many earn in 2022-24, against the others. For breaks, states and twins `wide`: the t their authors published to 2021; not in (2) and (3).
  THE OLD YEARS ARE A GUIDE if (3) is above 95 of 100 deals. Expected: yes, weakly (0.2 to 0.4).
EXPECTED: 0 to 3 variants pass, among those that follow the trend; the shuffled list gives one or more in about 5 deals of 100.
Why this can't leak: each family's own note; every function gets the whole series and is proven by its author not to look ahead; here `test` cuts the prices at 2023-06 and checks that no earlier position moves."""
import json, sys, zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; FAST = HERE.parent; sys.path[:0] = [str(FAST / d) for d in ("patterns", "patterns/share", "scales", "scales/share", "premium", "twins", "size")] + [str(FAST), str(FAST.parent)]
import os; os.environ["TWINS_CACHE"] = str(Path.home() / "recent_twins"); os.environ.setdefault("STUDY_CACHE", "/root/study_cache")
import numpy as np, pandas as pd, fast, candles
CACHE = Path.home() / "recent_cache"; KEEP = CACHE / "blocks"; T = HERE / "tables"; OLD, NEW, LAST = "2017-11-15", "2022-01-01", "2024-12-31"; BAR = 3.9; COUNT = 433; NEWDAYS = pd.date_range(NEW, LAST); B = 20; NB = len(NEWDAYS) // B
fast.CHOOSE = LAST; CUT = None
def cutoff(x): x = x[:LAST + " 23:59"]; return x if CUT is None else x[:CUT]
_P = {}
def binance(bar="1h", coins=None):
    if bar not in _P:
        x = pd.read_pickle(CACHE / "spot.pkl"); born = x["close"].apply(lambda s: s.first_valid_index()) + pd.Timedelta("90D"); y = {k: cutoff(v.where(v.index.to_numpy()[:, None] >= born.to_numpy()[None, :])) for k, v in x.items()}
        A = {**fast.AGG, "value": "sum"}; p = {k: (v if bar == "1h" else v.resample(bar).sum(min_count=1) if A[k] == "sum" else v.resample(bar).agg(A[k])) for k, v in y.items()}; _P[bar] = {**{k: v.asfreq(bar) for k, v in p.items()}, "bar": bar, "from": None, "read": "2022 to 2024"}
        assert _P[bar]["close"].index[-1] < pd.Timestamp("2025-01-01")
    p = _P[bar]; return p if coins is None else {k: (v[[c for c in coins if c in v]] if isinstance(v, pd.DataFrame) else v) for k, v in p.items()}
def kraken_spot(bar="1h", **_):
    o = {k: {} for k in fast.AGG}
    for c in fast.COINS:
        d = pd.read_csv(fast.cs.LOCAL / f"kraken_{c}USD_1h.csv", usecols=["timestamp", *fast.AGG]); d.index = pd.to_datetime(d.timestamp); d = cutoff(d[~d.index.duplicated()].sort_index()); d = d[d.index[0] + pd.Timedelta("90D"):] if len(d) else d
        for k in o: o[k][c] = d[k]
    return {**{k: pd.DataFrame(v).asfreq("1h")["2017":] for k, v in o.items()}, "bar": "1h", "from": None, "read": ""}
candles.panel = binance; fast.panel = binance
# ---------- the families: each gives (name, position, prices it is judged on, the way believed?, pair) ----------
def f_beliefs(n, bar):
    import beliefs as b; px = binance(bar); p = b.signals(n, px)[0]; px = {k: (v[["BTC"]] if isinstance(v, pd.DataFrame) else v) for k, v in px.items()} if n == "cme_gap" else px
    for w, s in (("believed", 1), ("opposite", -1)): yield f"belief {n} {bar} {w}", p * s, px, s > 0
def f_shapes(kind):
    import shapes as M, shapes2 as S2, shapes4 as S4
    if kind in ("alike_own", "alike_all", "groups"):
        M.load({b: binance(b) for b in M.BARS})
        for b in M.BARS: yield f"shapes {kind} {b}", M.position(M.DATA[b][0], M.decide(kind, b, M.DATA), M.PX[b]), binance(b), True
    else:
        px = binance("1h"); E, U = S2.expected(px, kind == "volume")
        for n in (("volume1",) if kind == "volume" else S2.NAMES[:3]): yield f"shapes {n} 1h", S2.position(n, E, U, px), px, True
        if kind != "volume":
            for K in (6, 24): yield f"shapes rel{K} 1h", S4.position(E, px["close"], K), px, True
def f_scales(bar):
    import patterns as P, together as G, clocks as K; px = binance(bar); S = P.positions(px)
    for n, (s, k, w) in S.items():
        if bar == "4h" and n in ("heavy_breakout", "heavy_up_rising"): continue
        for big in (False, True): yield f"scales {bar} {n}{' large' if big else ''}", P.hold(s & P.big(binance("1h"), px["close"].index, bar, k) if big else s, k, w), px, True
    for n, p in G.make(px).items():
        if bar == "1h" or n in ("D breakdown 4h, short", "E flat_after_rise 4h, no market"): yield f"scales {n}", p, px, True
    if bar == "4h": s, k = K.lift(px["close"]); p = P.hold(s, k, 1); yield "scales lift 4h, long only", p, px, True; yield "scales lift 4h, against the average coin", G.neutral(p, px["close"]), px, True
def f_hours():
    px = binance("1h"); C = px["close"].ffill(limit=3); u = C.pct_change(fill_method=None).rolling(720, min_periods=600).std()
    for L in (1, 4, 24):
        s = ((C / C.shift(L) - 1) / (u * L ** .5)).clip(-2, 2) / 2
        for H in (1, 4, 24):
            for w, g in (("follow", 1), ("against", -1)): yield f"hours move{L}_hold{H} {w}", g * s.fillna(0).rolling(H, min_periods=1).mean(), px, g > 0
def f_coins():
    px = binance("1d"); C = px["close"]; _, K = fast.cs.books(C, px["value"], C.notna()); n = (C.ffill().notna()).sum(axis=1)
    for k in ("rev1", "rev3", "calm28", "vol28"): yield f"coins {k} 1d", K[k].mul(n, axis=0), px, True
def f_events():
    px = binance("1h"); C = px["close"]; i = C.index + pd.Timedelta("1h"); h = pd.Timedelta("1h"); q = pd.read_csv(FAST / "events/share/calendar.csv"); q["t"] = pd.to_datetime(q.utc); q = q[(q.t > "2017-08") & (q.t < "2024-12-30")]; one = pd.DataFrame(0., C.index, C.columns)
    for k, a, z in (("fomc", 11, 12), ("cpi", 13, 14), ("jobs", 15, 16)):
        P, Q = one.copy(), one.copy(); e = q[(q.kind == k) & (q.known_ahead == 1)].t
        for t in e:
            o = (t - pd.Timedelta("15min")).floor("h"); P[(i >= o - 24 * h) & (i < o)] = 1.; s, d = t.floor("h") - h, (t + h).ceil("h")       # the bar closing at the last full hour before; the decision a full hour after
            if d - h in C.index and s in C.index: m = np.sign(C.loc[d - h] / C.loc[s] - 1).fillna(0); w = (i >= d) & (i < d + 24 * h); Q.iloc[np.flatnonzero(w)] = np.tile(m.to_numpy(), (int(w.sum()), 1))
        yield f"events {a} {k} long before", P.where(C.notna()), px, True; yield f"events {z} {k} follow after", Q.where(C.notna()), px, True
    for k, a, z in (("expiry_month", 17, 18), ("expiry_week", 19, 20)):
        P, Q = one.copy(), one.copy()
        for t in q[q.kind == k].t: P[(i >= t - 24 * h) & (i < t)] = -1.; Q[(i >= t) & (i < t + 24 * h)] = 1.
        yield f"events {a} {k} short before", P.where(C.notna()), px, True; yield f"events {z} {k} long after", Q.where(C.notna()), px, True
def f_premium(part):
    fast.panel = kraken_spot        # their modules read it when they are imported; given() puts Binance back for the other families
    import wave1 as w; w.load = lambda n: (lambda x: {k: cutoff(v) for k, v in x.items()})(pd.read_pickle(CACHE / f"{n}.pkl")); px = binance("1h")
    if part == "wave1":
        for n, (kind, x, e) in w.signals(kraken_spot()).items():
            for H in (4, 24):
                for g in (-1, 1): yield f"premium {n} {H}h {'against' if g < 0 else 'with'}", g * (w.extreme(x, H) if kind == "x" else w.ranked(x, H)), px, g == e
    if part == "wave2":
        import wave2 as w2
        for n, p in w2.build().items(): yield f"premium {n}", p, px, "reversed" not in n
    if part == "wave4":
        import wave4 as w4
        for n, p in w4.V.items(): yield f"premium {n.replace(' *', '')}", p, px, n.endswith("*")
def f_sign():
    import sign, sign2; C = binance("1h"); px = binance("4h")
    for n, p in sign.signals(C).items(): yield f"size {n}", p, px, True
    yield "size smooth", sign2.signal(C["close"], "smooth"), px, True
class Got(Exception): pass
def taken(f):
    """the position and prices another direction's function hands to the judge"""
    def j(pos, px, *a, **k): e = Got(); e.x = (pos, px); raise e
    keep, fast.judge = fast.judge, j
    try: f()
    except Got as e: return e.x
    finally: fast.judge = keep
def twins_data():
    d = Path(os.environ["TWINS_CACHE"]); d.mkdir(exist_ok=True)
    if not (d / "hourly_USDT.pkl").exists(): x = pd.read_pickle(CACHE / "all.pkl"); pd.to_pickle({k: x[k].drop(index=x[k].index[:0]) for k in ("close", "value")}, d / "hourly_USDT.pkl"); pd.to_pickle({k: x[k].iloc[:, :0] for k in ("close", "value")}, d / "hourly_BTC.pkl")
def f_twins(part, l):
    import twins as t, big_gap as g, break_it as k, moving_gap as m; R = {"12/6": (12, 6), "3/1": (3, 1)}; C, V = t.data(l); C, V = cutoff(C), None if V is None else cutoff(V)
    if part == "base": J = [(f"{l} {b} {r}", dict(bar=b, form=f, trade=d)) for r, (f, d) in R.items() for b in ("1d", "4h", "1h")]
    if part == "exits": J = [(f"{l} 4h {r} {n}", dict(bar="4h", form=f, trade=d, **x)) for r, (f, d) in R.items() for n, x in (("stop 4", {"stop": 4.}), ("7 days", {"limit": 7}))] + ([(f"ours 4h {r} same kind", dict(bar="4h", form=f, trade=d, same=True)) for r, (f, d) in R.items()] if l == "ours" else [])
    if part in ("base", "exits"):
        for n, q in J: yield f"twins {n}", *taken(lambda: t.score(n, C, V, **q)), True
    if part == "big":
        ls = g.twin_lists(C.resample("D").last(), V.resample("D").sum(), t.renewals(C, 3, 1))
        for n, q in (("a) twins", {}), ("b) all others", {"hedge": "all"}), ("c) alone", {"hedge": None})): yield f"twins {n}", *taken(lambda: g.money(C, g.positions(C, ls, **q), n)), True
    if part == "moving":
        ok = {a: {c for c, s in d.items() if s <= 5e-4} for a, d in k.steps(t.renewals(C, 3, 1)).items()} if l == "wide" else None
        for W in (5, 10, 30): yield f"twins {l} moving {W} days", *taken(lambda: g.money(C, m.pos_moving(C, V, W, ok), "x", unit=1., start="2017-12-01")), True
JOBS = [(f_beliefs, (n, b)) for b in ("1h", "4h", "1d") for n in ("double shoulders triangle flag breakout breakout_vol support fib382 fib500 fib618 hammer engulfing doji soldiers inside golden rsi rsi_div macd bollinger squeeze round_stop round_cross rotation cme_gap turn_month tuesday moon alt_season").split()
        if not (n == "shoulders" and b == "1d")]
def jobs():
    import beliefs as b; J = [j for j in JOBS if j[1][1] in b.SCALES[j[1][0]]]
    return [(f_shapes, (k,)) for k in ("alike_own", "alike_all", "groups", "gain", "volume")] + [(f_twins, a) for a in (("base", "wide"), ("exits", "wide"), ("big", "wide"), ("moving", "wide"), ("base", "ours"), ("exits", "ours"), ("moving", "ours"))] + [(f_scales, ("1h",)), (f_scales, ("4h",)), (f_hours, ()), (f_coins, ()), (f_events, ()), (f_sign, ())] + [(f_premium, (p,)) for p in ("wave1", "wave2", "wave4")] + J
def given(j): fast.panel = binance; r = list(j[0](*j[1])); fast.panel = binance; return r
# ---------- the measure ----------
tt = lambda d: round(float(d.mean() / d.std() * len(d) ** .5), 2) if len(d) > 30 and d.std() > 0 else None
def era(d, g, m, on, a, z):
    """one era's figures; days counted from its first trade, as fast.judge does"""
    on = on[a:z]
    if not on.any(): return None
    a = on.idxmax(); d, g, m = d[a:z], g[a:z], m[a:z]
    if len(d) < 200: return None
    own = g - (g.cov(m) / m.var()) * m; return {"t": tt(d), "sharpe": fast.sh(d), "t before costs": tt(g), "t before costs, no market": tt(own), "years": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year) if len(v) > 30}, "days": len(d), "a day, %": round(100 * float(d.mean()), 4)}
def measure(name, p, px, way):
    o = {"name": name, "bar": px["bar"], "believed": bool(way)}; X = {}
    for late in (0, 1):
        h, r, g, c, f, t, n = fast.run(p, px, late); day = lambda x: x.sum(axis=1).div(n).fillna(0).resample("D").sum(); G, K = day(g), day(c) + day(f); m = r.sum(axis=1).div(n).fillna(0).resample("D").sum(); on = h.abs().sum(axis=1).resample("D").sum() > 0
        for e, a, z in (("old", OLD, "2021-12-31"), ("new", NEW, LAST)):
            q = era(G - K, G, m, on, a, z)
            if late: o[e] = {**o[e], "late sharpe": q["sharpe"], "late t": q["t"]} if o.get(e) and q else o.get(e)
            else: o[e] = q
        if not late: tr = t[NEW:].sum().sum(); o["a dollar traded, bps, new"] = round(1e4 * float(g[NEW:].sum().sum() / tr), 1) if tr else None
        if o.get("new"):
            H, Q = (x[NEW:LAST].to_numpy("f4") for x in (h.div(n, axis=0).fillna(0), r)); w = len(H) // len(NEWDAYS)
            if len(H) == w * len(NEWDAYS):
                H, Q = (x[:NB * B * w].reshape(NB, B, -1) for x in (H, Q)); X[f"D{late}"] = np.stack([H[:, k] @ Q[:, k].T for k in range(B)], 2).astype("f4"); X[f"K{late}"] = K[NEW:LAST].to_numpy("f4"); X[f"G{late}"] = G[NEW:LAST].to_numpy("f4"); X["M"] = m[NEW:LAST].to_numpy("f4")
    if X: np.savez(KEEP / f"{zlib.crc32(name.encode()):08x}.npz", name=name, **X)
    return o
def one(k):
    f, a = jobs()[k]; tag = f"{f.__name__}_{'_'.join(a)}"; out = CACHE / f"done_{tag}.json"
    if out.exists(): return json.loads(out.read_text())
    r = [measure(*x) for x in given((f, a))]; out.write_text(json.dumps(r)); print(tag, len(r), flush=True); return r
def minutes_part():
    """breaks.py and states.py with their own simulator, on 2022-2024"""
    out = CACHE / "done_minutes.json"
    if out.exists(): return json.loads(out.read_text())
    import minutes, breaks as b; minutes.DIR = Path.home() / "binance_1m_recent"; b.A, b.Z = pd.Timestamp(NEW), pd.Timestamp(LAST); b.DAYS = NEWDAYS; import states as s; J = [(f"{H}h k{k} {'follow' if w > 0 else 'against'} {q}", H, k, w, q) for H in b.HS for k in b.KS for w in b.WAYS for q in b.SETS]; R = []
    r, d, _ = b.run([(*j, 0) for j in J] + [(j[0] + " LATE", *j[1:], 60) for j in J], verbose=False); r2, d2, _ = s.run({**s.J, **{k + " LATE": {**j, "late": 60} for k, j in s.J.items()}}); P = {**json.loads((FAST / "size/breaks.json").read_text()), **json.loads((FAST / "size/states.json").read_text())}
    for n in [j[0] for j in J] + list(s.J): q = {**r, **r2}; v, l, u = q[n], q[n + " LATE"], P[n]; R.append({"name": f"size minutes {n}", "bar": "1m", "believed": "against" not in n, "new": {"t": v["t"], "sharpe": v["sharpe"], "years": v["sharpe by year"], "late sharpe": l["sharpe"], "days": len(NEWDAYS), "a day, %": v["a day, % of the account"]}, "old": {"t": u["t"], "sharpe": u["sharpe"], "published": True}})
    out.write_text(json.dumps(R)); return R
def passes(o, bar=BAR): n = o.get("new"); y = [v for v in (n or {}).get("years", {}).values()]; return bool(n and n["t"] and n["t"] >= bar and (n.get("late sharpe") or 0) > 0 and len(y) == 3 and all((v or 0) > 0 for v in y))
def published():
    P = {}
    for f in ("base", "exits", "big_gap", "moving_gap"):
        for x in json.loads((FAST / f"twins/{f}.json").read_text()):
            if "t" in x: P[f"twins {x['name']}"] = {"t": x["t"], "sharpe": x["sharpe"], "published": True}
    return P
if __name__ == "__main__":
    c = sys.argv[1]; KEEP.mkdir(parents=True, exist_ok=True); T.mkdir(exist_ok=True)
    if c in ("run", "test"): twins_data()
    if c == "list":
        import beliefs as b, states as s; J = jobs(); n = {"beliefs": 2 * sum(j[0] is f_beliefs for j in J), "shapes": 15, "scales": 36 + 19 + 2, "hours": 18, "coins": 4, "events": 10, "premium": 67, "size": 13 + 54 + len(s.J), "twins": 31}; print(n, sum(n.values())); assert sum(n.values()) == COUNT and len(s.J) == 22
    if c == "test":
        a = binance("1h"); f = pd.read_pickle(Path.home() / "binance_15m/BTC.pkl").close.resample("h").last(); x = pd.concat([a["close"].BTC[:"2021-12-31 23:00"], f], axis=1).dropna(); assert (abs(x.iloc[:, 0] / x.iloc[:, 1] - 1) < 1e-9).all(); print("BTC to 2021: the same closes as direction 1's candles,", len(x), "hours")
        J = jobs(); K = [k for k, j in enumerate(J) if j[0] in (f_hours, f_coins, f_events, f_sign, f_scales, f_premium) or (j[0] is f_shapes and j[1][0] == "gain") or j == (f_twins, ("moving", "ours"))]
        full = {x[0]: x[1] for k in K for x in given(J[k])}; end = pd.Timestamp("2023-06-14 23:00"); _P.clear(); CUT = end; [sys.modules.pop(m, None) for m in ("wave2", "wave4")]; import twins as tw; tw._D.clear(); bad = []; seen = 0
        for k in K:
            for x in given(J[k]): p, q = full[x[0]][:"2023-06-13 23:00"].fillna(0), x[1][:"2023-06-13 23:00"].fillna(0); q = q.reindex(columns=p.columns).fillna(0); seen += 1; bad += [x[0]] if not np.allclose(p.to_numpy(float), q.to_numpy(float), atol=1e-6) else []
        print(seen, "variants with prices cut at", end, "| an earlier position moved:", bad)
    if c == "run":
        with ProcessPoolExecutor(4) as ex: R = [o for r in ex.map(one, range(len(jobs())), chunksize=1) for o in r]
        R += minutes_part(); P = published(); names = [o["name"] for o in R]; assert len(R) == COUNT == len(set(names)), (len(R), len(set(names)))
        for o in R:
            if o["name"] in P and not o.get("old"): o["old"] = P[o["name"]]
        (T / "variants.json").write_text("[\n" + ",\n".join(json.dumps(o) for o in R) + "\n]\n"); print(len(R), "variants measured")
    if c == "shuffle":
        R = json.loads((T / "variants.json").read_text()); rng = np.random.default_rng(0); perm = np.stack([rng.permutation(NB) for _ in range(1000)]); yr = NEWDAYS[:NB * B].year.to_numpy(); Z = {}; ST = []; names = []; own = {o["name"]: o for o in R}
        for f in sorted(KEEP.glob("*.npz")):
            z = np.load(f); n = str(z["name"])
            if n not in own or "D1" not in z.files: continue
            s = []; names.append(n); L = NB * B
            assert np.allclose(z["D0"][np.arange(NB), np.arange(NB)].reshape(L), z["G0"][:L], atol=1e-5), n      # each block on its own days: the real gain
            for late in (0, 1): g = z[f"D{late}"][np.arange(NB)[None], perm].reshape(1000, L).astype(float); d = g - z[f"K{late}"][:L]; first = int(np.argmax(np.abs(z[f"D{late}"]).sum((1, 2)) > 0)) * B; d, g = d[:, first:], g[:, first:]; s.append((d, g))
            (d, g), (l, _) = s; q = lambda x: x.mean(1) / np.where(x.std(1, ddof=1) > 0, x.std(1, ddof=1), np.inf) * x.shape[1] ** .5; y = yr[first:]; m = z["M"][:L].reshape(NB, B)[perm].reshape(1000, L)[:, first:].astype(float); e = m - m.mean(1, keepdims=True); own_g = g - ((g * e).sum(1) / (e ** 2).sum(1))[:, None] * m
            t = q(d); ST.append({"t": t, "tg": q(g), "tm": q(own_g), "ok": (l.mean(1) > 0) & np.all([d[:, y == k].mean(1) > 0 if (y == k).any() else np.zeros(1000, bool) for k in (2022, 2023, 2024)], 0)})
        S = {k: np.stack([x[k] for x in ST]) for k in ST[0]}; best = np.where(S["ok"], S["t"], -9).max(0); real = [own[n] for n in names]; np.savez_compressed(CACHE / "shuffled.npz", names=names, **S)
        out = {"variants": len(names), "pass at 3.9: really": sum(passes(o) for o in real), "dealt again, on average": round(float(((S["t"] >= BAR) & S["ok"]).sum(0).mean()), 3), "deals with at least one, of 100": round(100 * float((best >= BAR).mean()), 1), "the t that 5 deals in 100 reach": round(float(np.quantile(best, .95)), 2)} | {f"above t {b}: really, dealt again on average": [sum(passes(o, b) for o in real), round(float(((S["t"] >= b) & S["ok"]).sum(0).mean()), 2)] for b in (1.5, 2, 2.5, 3)}
        (T / "shuffle.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
    if c == "table":
        R = json.loads((T / "variants.json").read_text()); z = np.load(CACHE / "shuffled.npz"); at = {n: i for i, n in enumerate(z["names"])}; L = {}; W = [o for o in R if o["believed"] and o.get("new") and o.get("old")]; fam = lambda o: " ".join(o["name"].split()[:1 if not o["name"].startswith("size m") else 2])
        rank = lambda a, b: float(pd.Series(a).corr(pd.Series(b), method="spearman"))
        for k, s, lab in (("t", "t", "1 after costs"), ("t before costs", "tg", "2 before costs"), ("t before costs, no market", "tm", "3 before costs, no market")):
            for g in [None] + sorted({fam(o) for o in W}):
                q = [o for o in W if (g is None or fam(o) == g) and o["old"].get(k) is not None and o["new"].get(k) is not None]; full = [o for o in q if o["name"] in at and not o["old"].get("published")]
                if len(full) < 8: continue
                a = [o["old"][k] for o in full]; b = [o["new"][k] for o in full]; r = rank(a, b); X = z[s][[at[o["name"]] for o in full]]; ra = pd.Series(a).rank().to_numpy(); rx = np.argsort(np.argsort(X, 0), 0); null = np.array([np.corrcoef(ra, rx[:, i])[0, 1] for i in range(X.shape[1])]); L[f"{lab} | {g or 'the whole list'}"] = {"variants": len(full), "link": round(r, 2), "dealt again: middle, 95 of 100 under": [round(float(np.median(null)), 2), round(float(np.quantile(null, .95)), 2)], "above, of 100 deals": round(100 * float((null < r).mean()), 1)}
        q = sorted((o for o in W if o["old"]["t"] is not None and o["new"]["t"] is not None), key=lambda o: -o["old"]["t"]); k = len(q) // 5; use = lambda x: {"variants": len(x), "earn in 2022-24, of 100": round(100 * np.mean([o["new"]["t"] > 0 for o in x])), "average t in 2022-24": round(float(np.mean([o["new"]["t"] for o in x])), 2)}; L["the best fifth to 2021"], L["the others"] = use(q[:k]), use(q[k:]); up = [o for o in q if o["old"]["t"] >= 2]; L["t of 2 or more to 2021"] = use(up) if up else None
        (T / "link.json").write_text(json.dumps(L, indent=1) + "\n"); [print(a, v) for a, v in L.items()]
        M = ["# The 433 variants, 2022-24 first (`recent.py`)", "", "Binance spot, after 9.5 bps a side and funding. p: t published by its author. Sorted by t in 2022-24.", "", "| Variant | t 2022-24 | Sharpe | One bar late | 2022, 23, 24 | A dollar traded, bps | t to 2021 | Without the market, before costs: old, new | |", "|---|---|---|---|---|---|---|---|---|"]
        for o in sorted(R, key=lambda o: -((o.get("new") or {}).get("t") or -99)): n, u = o.get("new") or {}, o.get("old") or {}; M.append(f"| {o['name']} | {n.get('t')} | {n.get('sharpe')} | {n.get('late sharpe')} | {', '.join(str(v) for v in n.get('years', {}).values())} | {o.get('a dollar traded, bps, new')} | {u.get('t')}{' p' if u.get('published') else ''} | {u.get('t before costs, no market')}, {n.get('t before costs, no market')} | {'PASSES' if passes(o) else ''} |")
        (HERE / "TABLE.md").write_text("\n".join(M) + "\n"); print("\n".join(M[:34]))
