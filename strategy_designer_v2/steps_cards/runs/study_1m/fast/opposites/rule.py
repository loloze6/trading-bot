"""Part 4 of RUN.md, the one rule: the opposite is out while the average sold coin has beaten bitcoin over the last 90 days.   VENV_PYTHON -W ignore opposites/rule.py test | hours | run   -> opposites/tables/rule.json, rule_days.csv.gz, seasons.csv
Why this can't leak: the lead, the list and the sizes of a day use closes up to the evening before (shifted by one); marks and highs only say what was lost; nothing after 2026-08-31 (asserted)."""
import io, json, sys, urllib.request, zipfile; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path; import numpy as np, pandas as pd, one_coin as o, pair as p
h, D1, Z = o.h, o.D1, p.Z; O = Path("/root/opposites"); MARK = .2
def lead(d, n=90): return (d["average coin"] - d.btc).rolling(n, min_periods=n).sum()
def gate(d, n=90): L = lead(d, n).shift(1); return (~(L > 0)).astype(float)            # held when the lead is not above 0, or not known yet
def aside(d, g): return g * d.net - (g - g.shift(1).fillna(g.iloc[0])).abs() * d.enter
def pair(bot, d, g=None, share=.25, run=None, days=1):
    """`run`: the same book filled at other prices (its days moved on by `late`); list, lead and sizes stay those of the closes."""
    s = .1 / (d.net.rolling(90, min_periods=60).std().shift(1) * 365 ** .5); e = d if run is None else run.reindex(d.index); x = e.net if g is None else aside(e, g); y = s * x; y.index = y.index + (days - 1) * D1; u = pd.concat({"bot": p.sized(bot), "opp": y, "size": s * share * (1 if g is None else g), "L": lead(d).shift(1)}, axis=1).dropna().drop(columns="L"); u["pair"] = (1 - share) * u.bot + share * u.opp; return u
def seasons(d, need=.3):
    """From a low to a high of the running sum of (average coin less bitcoin), rises of `need` or more that did not give `need` back."""
    c = (d["average coin"] - d.btc).cumsum(); out = []; lo = hi = 0; up = False; v = c.to_numpy(); v = np.r_[0., v]
    for i in range(1, len(v)):
        if not up:
            if v[i] < v[lo]: lo = i
            elif v[i] - v[lo] >= need: up, hi = True, i
        else:
            if v[i] > v[hi]: hi = i
            elif v[hi] - v[i] >= need: out.append((lo, hi)); up, lo = False, i
    if up: out.append((lo, hi))
    return [(d.index[a], d.index[b - 1], float(v[b] - v[a])) for a, b in out]              # first day of the rise, last day, size
def hour_table():
    """Price at 01:00 of the NEXT day, set on the day whose close it follows: list A, 2022 to 2026-08."""
    PC, PV, *_ = o.tables(); d = o.months(PC, PV, 0, 60, "2022-01-01", "2026-08-01"); need = {(c, m) for c, m in d[["coin", "month"]].itertuples(index=False)} | {("BTCUSDT", m) for m in d.month.unique()}; need |= {(c, m - pd.offsets.MonthBegin(1)) for c, m in need if m > pd.Timestamp("2022-01-01")}; need |= {(c, m + pd.offsets.MonthBegin(1)) for c, m in need if m < pd.Timestamp("2026-08-01")}
    def one(a):
        for k in range(4):
            try: x = o.hour_file(a[0], a[1], "perp"); return a, x[x.index.hour == 1].o
            except urllib.error.HTTPError as e:
                if e.code == 404: return a, None
            except Exception: pass
        return a, "failed"
    with ThreadPoolExecutor(16) as ex: G = list(ex.map(one, sorted(need)))
    bad = [a for a, x in G if isinstance(x, str)]; print(len(G), "coin-months of hours,", sum(x is None for _, x in G), "without a file,", len(bad), "failed"); assert not bad; T = {}
    for (c, m), x in G:
        if x is not None: T.setdefault(c, []).append(x)
    T = pd.DataFrame({c: pd.concat(v).sort_index() for c, v in T.items()}); T.index = T.index.normalize() - D1; T.to_pickle(O / "one_oclock.pkl")
def mark_high(c, m):
    c = o.real(c)
    f = O / "mark" / f"{c}_{str(m)[:7]}.csv"; f.parent.mkdir(exist_ok=True)
    if not f.exists():
        try: b = urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/futures/um/monthly/markPriceKlines/{c}/1d/{c}-1d-{str(m)[:7]}.zip", headers={"User-Agent": "research-client"}), timeout=60).read()
        except urllib.error.HTTPError: return None
        z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float); pd.DataFrame({"t": x[0], "h": x[2]}).to_csv(f, index=False)
    x = pd.read_csv(f); return pd.Series(x.h.to_numpy(), pd.to_datetime(x.t.astype("int64"), unit="ms"))
def episodes(D, size, PC, F, highs):
    """Most taken by each coin over an episode, share of the account: sums of (move less funding received) x its share, from the lowest sum to the worst moment after. `highs`: day's high over the close before, less 1 (traded; the mark where it counts)."""
    full = PC.ffill(); r = full.pct_change(); W = {}
    for m, g in D.groupby("month"):
        t = pd.date_range(m, min(m + pd.offsets.MonthEnd(0), Z))
        for c, s in g[["coin", "s"]].itertuples(index=False): W.setdefault(c, []).append(pd.Series(s, t))
    best = []
    for c, v in W.items():
        w = pd.concat(v) * size.reindex(pd.concat(v).index).fillna(0); l = (w * (r[c].reindex(w.index) - F[c].reindex(w.index).fillna(0))).fillna(0); cum = np.r_[0., l.cumsum().to_numpy()]; low = np.minimum.accumulate(cum)[:-1]; hi = highs.get(c, pd.Series(dtype=float)).reindex(w.index).fillna(r[c].reindex(w.index)).fillna(0); top = cum[:-1] - low + w.to_numpy() * hi.to_numpy(); end = cum[1:] - low; x = np.nanmax(np.maximum(top, end)) if len(w) else 0.; i = int(np.nanargmax(np.maximum(top, end))); best.append((c, float(x), w.index[i]))
    return pd.DataFrame(best, columns=["coin", "taken", "on"]).sort_values("taken", ascending=False)
def test():
    ix = pd.date_range("2020-01-01", periods=400); r = np.random.default_rng(0); d = pd.DataFrame({"btc": 0., "average coin": np.r_[np.full(150, -.011), np.full(100, .02), np.full(150, -.02)], "net": .001, "enter": .002}, ix); g = gate(d); assert g.iloc[:182].all() and g.iloc[182] == 0
    k = lead(d); first = int(np.argmax(g.to_numpy() == 0)); assert k.iloc[first - 1] > 0 >= k.iloc[first - 2]; back = first + int(np.argmax(g.to_numpy()[first:] == 1)); assert k.iloc[back - 1] <= 0 < k.iloc[back - 2]; x = aside(d, g); assert abs(x.iloc[first] + .002) < 1e-12 and abs(x.iloc[first + 1]) < 1e-12 and abs(x.iloc[back] - (.001 - .002)) < 1e-12
    s = seasons(d); assert len(s) == 1 and s[0][0] == ix[150] and s[0][1] == ix[249] and abs(s[0][2] - 2.) < 1e-9; e = d.copy(); e["average coin"] = 5.; g2 = gate(pd.concat([d.iloc[:300], e.iloc[300:]])); assert (g2.iloc[:301] == g.iloc[:301]).all()       # tomorrow's prices change nothing today
    C = pd.DataFrame({"AUSDT": [1., 1, 2, 4, 1, 1]}, ix[:6]); D = pd.DataFrame({"month": [ix[0]], "coin": ["AUSDT"], "s": [.1]}); q = episodes(D, pd.Series(1., ix[:6]), C, C * 0, {"AUSDT": pd.Series({ix[3]: 1.5})}); assert abs(q.taken.iloc[0] - (.1 * 1 + .1 * 1.5)) < 1e-12; print("tests: the day it steps out and comes back, the cost of both, a season's two ends, nothing read ahead, one coin's episode: ok")
sh = lambda x: float(x.mean() / x.std() * 365 ** .5)
SPAN = {"all": ("2018", "2026"), "2018-21": ("2018", "2021"), "2022-26": ("2022", "2026"), "2018-19": ("2018", "2019"), **{str(y): (str(y), str(y)) for y in range(2020, 2027)}}
def table(u, v, block=30):
    """u: the rule's pair, v: the plain pair, the same days."""
    out = {}; r = np.random.default_rng(0); w = u[["bot", "pair", "opp"]].join(v[["pair", "opp"]].rename(columns={"pair": "plain", "opp": "plain opp"})).dropna(); spans = SPAN | {"all without 2021": None}
    for n, k in spans.items():
        z = w[w.index.year != 2021] if k is None else w[k[0]:k[1]]
        if len(z) < 60: continue
        m = len(z) // block; q = z.to_numpy()[:m * block].reshape(m, block, 5)[r.integers(0, m, (2000, m))].reshape(2000, -1, 5); s = q.mean(1) / q.std(1) * 365 ** .5; g = lambda a, b: f"{sh(z.iloc[:, a]) - sh(z.iloc[:, b]):+.2f} ({(s[:, a] - s[:, b]).std():.2f})"
        out[n] = {"days": len(z), "bot": round(sh(z.bot), 2), "plain pair": round(sh(z.plain), 2), "rule's pair": round(sh(z.pair), 2), "RULE LESS BOT": g(1, 0), "plain less bot": g(3, 0), "rule less plain": g(1, 3), "opposite: plain, rule": [round(sh(z["plain opp"]), 2), round(sh(z.opp), 2)], "fall at equal swing: bot, plain, rule": [p.fall10(z.bot), p.fall10(z.plain), p.fall10(z.pair)]}
    return out
def highs_of(D, ups):
    """Day's high over the close before, less 1: the exchange's mark where the traded high was 30 % or more up, the traded one elsewhere."""
    HI = pd.concat([h.EX.read("perp", "/root/later/before")["high"], h.EX.read("perp")["high"]]).groupby(level=0).last(); G = pd.read_pickle(O / "highs.pkl"); PC = o.tables()[0].ffill(); H, need = {}, []
    for c, m, x in G:
        if (c, m) not in ups: continue
        if c in o.SPLIT["perp"]: x = x.copy(); x.loc[:pd.Timestamp(o.SPLIT["perp"][c][0]) - D1] *= o.SPLIT["perp"][c][1]
        v = HI[c][m:m + pd.offsets.MonthEnd(0)].dropna(); lost = v.index.difference(x.index); x = pd.concat([x, pd.DataFrame({"h": v[lost], "c": PC[c][lost]})]).sort_index()
        c0 = PC[c].at[m - D1]; prev = np.r_[c0, x.c.to_numpy()[:-1]]; s = pd.Series(x.h.to_numpy() / prev - 1, x.index); H[c, m] = (s, pd.Series(prev, x.index)); need += [(c, m)] if s.max() >= .3 and c not in o.SPLIT["perp"] else []        # around an exchange of tokens the mark is still in the old coin: the traded high is kept
    with ThreadPoolExecutor(16) as ex: M = dict(zip(need, ex.map(lambda a: mark_high(*a), need)))
    n = 0
    for k, x in M.items():
        if x is None: n += 1; continue
        s, prev = H[k]; y = (x[~x.index.duplicated()].reindex(s.index) / prev - 1); H[k] = (y.fillna(s), prev)
    out = {}; [out.setdefault(c, []).append(s) for (c, m), (s, _) in sorted(H.items(), key=lambda a: a[0][1])]; print("coin-months without a day's high:", len(ups - set(H)), sorted((c, str(m)[:7]) for c, m in ups - set(H))[:6]); print("marks read for", len(need), "coin-months,", n, "without a mark file"); return {c: (lambda x: x[~x.index.duplicated()])(pd.concat(v)) for c, v in out.items()}
def run():
    import costs; PC, PV, SC, SV, F = o.tables(); B = pd.read_csv(O / "bot_days.csv.gz", parse_dates=["day"]); q = B[B.book == "replay"].set_index("day").gain_our_cost; bot = q.reindex(pd.date_range(q.index[0], Z)).fillna(0); X = {}; out = {}; days = {}
    names = {h.base(c) for c in o.months(PC, PV, 0, 60, "2022-01-01", "2026-08-01").coin}; K = costs.contracts(names); on = lambda c, m: K.get(h.base(c), (0, "9"))[1] <= str(m.date())
    both = lambda lo, hi, least, **k: pd.concat([p.daily(SC, SV, None, lo, hi, "2018-01-01", "2021-12-31", least, **{a: v[0] for a, v in k.items()}), p.daily(PC, PV, F, lo, hi, "2022-01-01", "2026-08-31", least, **{a: v[1] for a, v in k.items()})])
    X["A"], X["B"] = both(0, 60, 8), both(100, 160, 15); X["C"] = p.daily(PC, PV, F, 0, 60, "2022-01-01", "2026-08-31", 15, allowed=on); late = (SC.ffill().shift(-1), PC.ffill().shift(-1)); rows = []; rng = np.random.default_rng(1); eps = {}
    for n, d in X.items():
        g = gate(d); u, v = pair(bot, d, g), pair(bot, d); t = table(u, v); r = {"30-day blocks": t, "90-day blocks": {k: {a: x[a] for a in ("RULE LESS BOT", "rule less plain")} for k, x in table(u, v, 90).items() if k in ("all", "2022-26")}, "from": str(u.index[0].date()), "days out, of 100": {k: round(100 * float((g.reindex(u.index)[a:z] == 0).mean())) for k, (a, z) in SPAN.items() if len(u[a:z]) > 59}, "moves in or out": int((g.reindex(u.index).diff().abs() > 0).sum())}
        real = sh(u.pair) - sh(u.bot); real2 = sh(u.pair["2022":]) - sh(u.bot["2022":]); gg = g.reindex(u.index); E = d.reindex(u.index); s = pair(bot, d)["size"] / .25; N = []
        for _ in range(1000):
            k = int(rng.integers(90, len(gg) - 90)); y = .75 * u.bot + .25 * s.reindex(u.index) * aside(E, pd.Series(np.roll(gg.to_numpy(), k), gg.index)); N.append((sh(y) - sh(u.bot), sh(y["2022":]) - sh(u.bot["2022":])))
        N = np.array(N); r["calendar moved at random: as good, of 100 (all; 2022-26); the middle one"] = [round(100 * float((N[:, 0] >= real).mean()), 1), round(100 * float((N[:, 1] >= real2).mean()), 1), [round(float(x), 2) for x in np.median(N, 0)]]
        for m in (28, 180): w = pair(bot, d, gate(d, m)).reindex(u.index).dropna(); r[f"neighbour, {m} days: less bot, less plain (all; 2022-26)"] = [round(sh(w.pair[a:]) - sh(z[a:].reindex(w.index[w.index >= a])), 2) for a in ("2018", "2022") for z in (u.bot, v.pair)]
        yr = len(u) / 365; r["points a year of the opposite at size 1: bitcoin leg, sold leg, costs: days in"], r["days out (not earned)"] = ([round(100 * float(x.sum()) / yr, 1) for x in (z.btc, z.moves - z.btc + z.funding, -z.cost)] for z in (E[gg == 1], E[gg == 0]))
        if n != "C":
            L = both(0 if n == "A" else 100, 60 if n == "A" else 160, 8 if n == "A" else 15, fill=late); a, b = pair(bot, d, g, run=L, days=2), pair(bot, d, run=L, days=2); r["filled one day late"] = {k: {i: x[i] for i in ("RULE LESS BOT", "plain less bot", "rule less plain")} for k, x in table(a, b).items() if k in ("all", "2018-21", "2022-26")}
            gone = {C is SC: {(c, m) for m in pd.date_range("2018-01-01", "2026-08-01", freq="MS") for c in C if m - D1 <= last[c] < min(m + pd.offsets.MonthEnd(0), pd.Timestamp("2021-12-31") if C is SC else Z)} for C in (SC, PC) for last in [C.apply(pd.Series.last_valid_index)]}; Q = both(0 if n == "A" else 100, 60 if n == "A" else 160, 8 if n == "A" else 15, allowed=(lambda c, m: (c, m) not in gone[True], lambda c, m: (c, m) not in gone[False])); gq = gate(Q); r["without the coin-months that stop"] = {k: {i: x[i] for i in ("RULE LESS BOT", "plain less bot")} for k, x in table(pair(bot, Q, gq), pair(bot, Q)).items() if k in ("all", "2022-26")}
            D = o.months(PC, PV, 0 if n == "A" else 100, 60 if n == "A" else 160, "2022-01-01", "2026-08-01", 8 if n == "A" else 15, half=False); assert all(D.groupby("month").size().reindex(pd.date_range("2022-01-01", "2026-08-01", freq="MS")).fillna(0).to_numpy() == d.coins.reindex(pd.date_range("2022-01-01", "2026-08-01", freq="MS")).fillna(0).to_numpy()), "not the list held"; H = highs_of(D, set(zip(D.coin, D.month))); k20 = 0., 50.
            for _ in range(60): m = sum(k20) / 2; k20 = (m, k20[1]) if h.fall(u.pair * m) < .2 else (k20[0], m)
            k = k20[1]; z = pair(bot, d)["size"]; r["size for a 20 % worst fall"] = round(k, 2); r["sold side then, share of the account: middle, most"] = [round(float((z * k)["2022":].median()), 3), round(float((z * k)["2022":].max()), 3)]
            for name, size in (("held whether in or out", z * k), ("the rule's days only", u["size"] * k)): e = episodes(D, size, PC, F, H); e["was"] = ["in" if g.reindex([t]).iloc[0] == 1 else "out" for t in e.on]; r[f"most one coin takes, % of the account, {name}"] = [f"{h.base(c)} {100 * x:.2f} {t.date()} ({w})" for c, x, t, w in e.head(6).itertuples(index=False)]; r[f"coins over 3 %, {name}"] = int((e.taken > .03).sum())
            if n == "A": one = pd.read_pickle(O / "one_oclock.pkl").reindex(PC.index); one = one.fillna(PC.ffill()[one.columns]); J = p.daily(PC, PV, F, 0, 60, "2022-01-01", "2026-08-31", 8, fill=one.reindex(columns=PC.columns)); dd = d["2022":]; r["corrections filled an hour late, 2022-26"] = {i: x for i, x in table(pair(bot, d, g, run=J)["2022":], pair(bot, d, run=J)["2022":])["2022-26"].items() if i in ("RULE LESS BOT", "plain less bot")}
            E2 = d.copy(); fu = E2["average coin"] - E2.btc; G2 = g; inside = pd.Series(False, E2.index)
            for a, b, size in seasons(E2): w = fu[a:b]; ot = G2[a:b] == 0; inside[a:b] = True; f = ot[ot].index; rows.append({"list": n, "from": str(a.date()), "to": str(b.date()), "size, points": round(100 * size), "avoided": round(100 * float(w[ot].sum())), "stepped out on": str(f[0].date()) if len(f) else "never", "points gone by then": round(100 * float(w[:f[0]].iloc[:-1].sum())) if len(f) else round(100 * size)})
            ou = (G2 == 0) & ~inside; r["outside the seasons, days out: number, what the opposite earned there at size 1, points in all"] = [int(ou.sum()), round(100 * float(E2.net[ou].sum()), 1)]; r["cost of going in and out, points a year at size 1"] = round(100 * float(((G2 - G2.shift(1).fillna(G2.iloc[0])).abs() * d.enter).sum()) / (len(d) / 365), 2)
        out[n] = r; days[n] = u.assign(plain=v.pair, held=g.reindex(u.index))
    T = pd.DataFrame(rows); T.to_csv(o.H / "tables/seasons.csv", index=False); ok = {n: {"all": sh(days[n].pair) - sh(days[n].bot), "2022-26": sh(days[n].pair["2022":]) - sh(days[n].bot["2022":]), "fall, bot and pair": [p.fall10(days[n].bot), p.fall10(days[n].pair)], "coins over 3 %": out[n]["coins over 3 %, held whether in or out"]} for n in "AB"}; out["THE MARKS"] = {n: {**x, "met": bool(x["all"] >= MARK and x["2022-26"] >= MARK and x["fall, bot and pair"][1] <= x["fall, bot and pair"][0] and not x["coins over 3 %"])} for n, x in ok.items()}
    (o.H / "tables/rule.json").write_text(json.dumps(out, indent=1, default=str) + "\n"); pd.concat(days, axis=1).to_csv(o.H / "tables/rule_days.csv.gz", float_format="%.6g")
    for n, r in out.items():
        print("\n######", n)
        for k, x in r.items(): print(" ", k, ":", "\n" + pd.DataFrame(x).T.to_string() if k == "30-day blocks" else x)
    print("\n## seasons\n" + T.to_string(index=False))
if __name__ == "__main__":
    test()
    if sys.argv[1] == "hours": hour_table()
    if sys.argv[1] == "run": run()
