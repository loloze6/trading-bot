"""Dig 10, failed_rise, part 1: what follows a rise that FAILS? Observation, 2018-01 to 2026-08, no rule (rule 19: these years prove nothing alone).   VENV_PYTHON look.py test | read   -> look.json, look.md
DATA: later/data.py's daily bars of every Binance dollar pair, dead ones in (perpetuals from 2020-10, spot before). COINS OF THE TIME: each quarter the 50 pairs most traded in the quarter before, first seen 90 days or more before, still traded the day before (fewer exist in 2018); the 4 final coins never. Beside: the first 25, the next 25.
EVENTS, on daily closes (00:00 UTC): HIGH = a close above every close of the 20 days before, none such in the 3 days before it (a new rise, once). LEVEL = the highest of those 20 closes, the one just passed.
  FAILED = one of the next 3 closes is under the level: known at that close. HELD = none of the 3 is: known at the third. A coin counts if it is of the time on the day of its high.
READ from the close where it is known, over 1, 2, 3, 5, 10 days: WHOLE move of the coin; COMMON = the average coin of the time over the same days; OWN = the difference. A coin that dies keeps its last price. ONE VOTE A DAY OF SIGNAL: the coins of a day are averaged. ORDINARY DAY: every day of the same year, the average coin.
  Error: blocks of 20 days redrawn (moves overlap). THE YEAR OUT, as in book/dips.py: whole less the year's ordinary day.
THE MARKET ITSELF: the same events on the average coin (its daily moves chained) and on bitcoin.
SQUEEZE: the largest rise of one coin over 10 days after its failure (closes), and of any coin of the time any day; what a short of 1 % of the account loses then.
COUNT: failed and held x 5 stretches x 9 years x (whole less the year, own) = 180 cells; beyond 2 errors, against 200 draws where all of a year's signal days are slid together by a random number of days inside the year.
MARKS, before any result:
 A FACT OF ITS OWN if at 5 or at 10 days the OWN part after a failure has one sign in 7 years of 9 and is beyond 2.5 errors over all years. THE SAME THING AS A34 (the year, not the event) if whole less the year stays within 2 errors at every stretch and the years' after-failure moves follow the years' ordinary moves at 0.6 or more. Both can be true: the first is about the coin, the second about the market.
EXPECTED: after a failure the coin does as the year does (A34 again); its own part slightly under 0 (-20 to -60 bps in 10 days), the most in 2022, 2025, 2026; a rise that held: own part above 0 in 2018-21 and 2023-24, nothing in the hard years. The market itself: 4 to 8 failures a year, too few to tell.
CAN'T LEAK: the list of a quarter uses the quarter before; an event is known at its close; only the year's average uses hindsight, as said. Entry at the close itself; what a minute later changes is measured on our 25 coins from 2022-11 (after.py's line in RUN.md)."""
import json, sys; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; H = (1, 2, 3, 5, 10); YR = range(2018, 2027); L0 = Path(__import__("os").environ.get("LATER_DIR", "/root/later"))
NOT = set("""BTCDOM DEFI BLUEBIRD FOOTBALL AAOI AAPL ADBE ALAB AMAT AMD AMZN ANTHROPIC APP ARM ASML ASTS AVGO AXTI BABA BE BITO BMNR BNC BRKB BX BZ CAT CBRS CIEN CL COHR COIN COPPER COST CRCL CRDO CRM CRWD CRWV CSCO CSOPSAMSUNG2L CSOPSKHYNIX2L CXMT DELL DIS DJT DKNG DRAM EBAY EWJ EWT EWY EWZ FLEX FLNC FWDI GDX
GEV GIGADEV GLW GME GOOGL GS HANMI HD HIMS HK0700 HK1810 HOOD HPE HYUNDAI IBM INTC INTW IONQ IREN IWM JPM KLAC KO KODEX200 KORU KSTR KUAISHOU LGELECTRONICS LITE LLY LRCX MARA MEITUAN META MINIMAX MRK MRNA MRVL MSFT MSTR MU MUU MVLL NATGAS NAVER NBIS NET NFLX NOK NOW NVDA NVO ONDS OPENAI ORCL PANW PAYP PDD PLTR POPMART
PYPL QCOM QNTX QQQ RDDT RIVN RKLB SAMSUNG SAMSUNGEM SHAZ SHOP SKDD SKHY SKHYNIX SKUU SLX SMCI SMH SNDK SNOW SNXX SOFI SONY SOXL SOXS SPCX SPY SQQQ STRC STXX TBT TEM TENCENT TER TMF TQQQ TSLA TSM TTWO TXN TZA UBER UNITREE URNM USAR UVXY V VRT VST WDC WEN WMT XAG XAU XBI XLE XPD XPT ZHIPU ZHONGJI ZM""".split())      # stocks, funds, metals, oil, indexes: not coins (found in the list before any result)
def base(p): return p[:-4].removeprefix("1000000").removeprefix("1000")
def data():
    sys.path.insert(0, str(HERE.parent / "later")); import exchanges as EX; S, P = EX.read("spot", L0), EX.read("perp", L0); return tuple({k: v[[p for p in v if base(p) not in NOT]] for k, v in d.items()} for d in (S, P))
def times(S, P, first=50, after=0):
    """for each day, the pairs of the time -> price table (perpetual from 2021-01's list, spot before), membership"""
    ix = pd.date_range("2017-10-01", "2026-08-31"); out = {}
    for n, d, a, z in (("spot", S, "2018-01-01", "2020-12-31"), ("perp", P, "2021-01-01", "2026-08-31")):
        c, v = d["close"].reindex(ix), d["value"].reindex(ix); born = v.apply(pd.Series.first_valid_index); m = pd.DataFrame(False, ix, c.columns)
        for q in pd.date_range(a, z, freq="QS"):
            s = v[q - pd.DateOffset(months=3):q - pd.Timedelta("1D")].sum(); s = s[(born[s.index] <= q - pd.Timedelta("90D")).fillna(False) & (v.loc[q - pd.Timedelta("1D")].reindex(s.index) > 0)].sort_values(ascending=False); m.loc[q:min(q + pd.offsets.QuarterEnd(0), pd.Timestamp(z)), s.index[after:first]] = True
        out[n] = (c, m, a, z)
    return out
def events(c, m):
    """-> two tables True on the day the failure / the holding is known; `m` read on the day of the high"""
    top = c.shift(1).rolling(20, min_periods=20).max(); hi = c > top; new = hi & ~(hi.shift(1, fill_value=False) | hi.shift(2, fill_value=False) | hi.shift(3, fill_value=False)) & m; F = pd.DataFrame(False, c.index, c.columns); alive = new.copy()
    for k in (1, 2, 3): bad = alive.shift(k, fill_value=False) & (c < top.shift(k)); F |= bad; alive &= ~bad.shift(-k, fill_value=False)
    return F, alive.shift(3, fill_value=False) & c.notna(), new
def moves(c, m):
    f = c.ffill(); W = {h: (f.shift(-h) / f - 1).where(c.notna()) for h in H}; return W, {h: w.where(m).mean(axis=1) for h, w in W.items()}
def votes(E, W, C): return {h: pd.DataFrame({"whole": W[h].where(E).mean(axis=1), "common": C[h]}).assign(own=lambda d: d.whole - d.common, n=E.sum(axis=1)).dropna(subset=["whole"]) for h in H}
def err(s, seed=0, n=500):
    g = s.groupby((s.index - pd.Timestamp("2018-01-01")).days // 20).agg(["sum", "count"]).to_numpy(); r = np.random.default_rng(seed); i = r.integers(0, len(g), (n, len(g))); return float((g[i, 0].sum(1) / g[i, 1].sum(1)).std())
def build(first=50, after=0, D=None):
    T = times(*(D or data()), first, after); V = {"FAILED": {h: [] for h in H}, "HELD": {h: [] for h in H}}; C = {h: [] for h in H}; cnt = []; sq = []
    for c, m, a, z in T.values():
        W, co = moves(c, m); F, G, N = events(c, m); [C[h].append(co[h][a:z]) for h in H]; cnt.append(pd.DataFrame({"high": N.sum(axis=1), "failed": F.sum(axis=1), "held": G.sum(axis=1), "coins": m.sum(axis=1)})[a:z])
        for n, E in (("FAILED", F), ("HELD", G)): v = votes(E, W, co); [V[n][h].append(v[h][a:z]) for h in H]
        x = W[10].where(F)[a:z].stack(); y = W[10].where(m)[a:z].stack(); sq += [("after a failure", *k, float(v)) for k, v in x.nlargest(5).items()] + [("any day", *k, float(v)) for k, v in y.nlargest(3).items()]
    return {n: {h: pd.concat(v) for h, v in d.items()} for n, d in V.items()}, {h: pd.concat(v) for h, v in C.items()}, pd.concat(cnt), sorted(sq, key=lambda q: -q[3])
def table(V, C, n=500):
    O = {}
    for e, d in V.items():
        for h, v in d.items():
            yr = C[h].groupby(C[h].index.year).mean(); v = v.assign(less=v.whole - v.index.year.map(yr).to_numpy()); o = O[f"{e} {h} d"] = {}
            for y in [*YR, "all", "hard: 2022, 2025, 2026", "others since 2018"]:
                w = v if y == "all" else v[v.index.year.isin((2022, 2025, 2026))] if str(y)[:4] == "hard" else v[~v.index.year.isin((2022, 2025, 2026))] if str(y)[:4] == "othe" else v[v.index.year == y]
                if len(w) == 0: o[str(y)] = {"votes": 0, "ordinary": 0, "whole": [0, 0], "less": [0, 0], "own": [0, 0]}; continue
                o[str(y)] = {"votes": len(w), "coins": int(w.n.sum()), "ordinary": round(1e4 * float(yr[y])) if y in yr.index else None, **{k: [round(1e4 * float(w[k].mean())), round(float(w[k].mean() / err(w[k], n=n)), 1)] for k in ("whole", "less", "own")}}
            a = pd.DataFrame({y: (o[str(y)]["whole"][0], o[str(y)]["ordinary"]) for y in YR}).T; o["years follow the ordinary"] = round(float(a[0].corr(a[1])), 2)
    return O
def series(p):
    c = p.to_frame("x"); m = c.notna(); F, G, _ = events(c, m); f = c.x.ffill(); o = {}
    for n, E in (("FAILED", F.x), ("HELD", G.x)):
        d = E.index[E]; d = d[d >= "2018"]; o[n] = {}
        for h in H: w = f.shift(-h) / f - 1; yr = w["2018":].groupby(w["2018":].index.year).mean(); v = w.reindex(d).dropna(); l = v - v.index.year.map(yr).to_numpy(); o[n][f"{h} d"] = {"events": len(v), "whole": round(1e4 * float(v.mean())), "less the year": [round(1e4 * float(l.mean())), round(float(l.mean() / l.std() * len(l) ** .5), 1)], "by year, whole (events)": {int(y): f"{1e4 * g.mean():.0f} ({len(g)})" for y, g in v.groupby(v.index.year)}, "hard years": f"{1e4 * v[v.index.year.isin((2022, 2025, 2026))].mean():.0f}"}
    return o
def cells(V, C):
    n = t = 0
    for e, d in V.items():
        for h, v in d.items():
            yr = C[h].groupby(C[h].index.year).mean(); v = v.assign(less=v.whole - v.index.year.map(yr).to_numpy())
            for y in YR:
                w = v[v.index.year == y]
                for k in ("less", "own"): t += 1; n += abs(w[k].mean() / err(w[k], n=100)) >= 2
    return n, t
def slid(D, r):
    """every coin's events of a year moved by the same number of days inside the year"""
    T = times(*D); V = {"FAILED": {h: [] for h in H}, "HELD": {h: [] for h in H}}; k = {y: int(r.integers(20, 340 if y < 2026 else 220)) for y in YR}
    for c, m, a, z in T.values():
        W, co = moves(c, m); F, G, _ = events(c, m)
        for n, E in (("FAILED", F), ("HELD", G)):
            E = pd.concat([pd.DataFrame(np.roll(g.to_numpy(), k[y], 0), g.index, g.columns) for y, g in E[a:z].groupby(E[a:z].index.year)]).reindex(c.index, fill_value=False) & m; v = votes(E, W, co); [V[n][h].append(v[h][a:z]) for h in H]
    return {n: {h: pd.concat(v) for h, v in d.items()} for n, d in V.items()}
def one(s): D = data(); r = np.random.default_rng(s); T = build(D=D)[1]; return [cells(slid(D, r), T)[0] for _ in range(25)]
def read():
    D = data(); V, C, cnt, sq = build(D=D); O = {"count by year": cnt.groupby(cnt.index.year).agg({"high": "sum", "failed": "sum", "held": "sum", "coins": "mean"}).round().astype(int).T.to_dict(), "table": table(V, C)}; n, t = cells(V, C)
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex: N = sum(ex.map(one, range(8)), [])
    O["cells beyond 2 errors"] = [n, t]; O["same, 200 slides: middle, 95 of 100, most"] = [float(np.median(N)), float(np.percentile(N, 95)), max(N)]
    for nm, a in (("first 25", (25, 0)), ("places 26 to 50", (50, 25))): v, c, _, _ = build(*a, D=D); x = table(v, c, 200); O[nm] = {k: {y: x[k][y] for y in ("all", "hard: 2022, 2025, 2026", "others since 2018")} for k in x if k[-4:] in ("10 d", " 5 d")}
    avg = pd.concat([pd.concat([c.pct_change(fill_method=None).where(m.shift(1, fill_value=False)).mean(axis=1)[a:z]]) for c, m, a, z in times(*D).values()]).fillna(0); S = D[0]["close"]["BTCUSDT"]; O["the average coin"] = series((1 + avg).cumprod()); O["bitcoin"] = series(S["2017-10":]); O["squeeze"] = [{"when": a, "day": str(b)[:10], "pair": c, "rise in 10 days, %": round(100 * v), "a short of 1 % of the account loses, %": round(v, 2)} for a, b, c, v in sq]
    g = O["table"]; ok = [q for q in ("5 d", "10 d") if abs(g[f"FAILED {q}"]["all"]["own"][1]) >= 2.5 and max(s := sum(g[f"FAILED {q}"][str(y)]["own"][0] > 0 for y in YR), 9 - s) >= 7]; O["A FACT OF ITS OWN"] = ok or "no"; O["THE SAME THING AS A34"] = bool(all(abs(g[f"FAILED {h} d"]["all"]["less"][1]) < 2 for h in H) and min(g[f"FAILED {h} d"]["years follow the ordinary"] for h in (5, 10)) >= .6)
    f = lambda v: f"{v[0]:+d} ({v[1]:+.1f})"; col = [2022, 2025, 2026, 2023, 2024, 2018, 2019, 2020, 2021, "hard: 2022, 2025, 2026", "others since 2018", "all"]; md = ["bps; in brackets errors from 0", "| | " + " | ".join(map(str, col)) + " | years follow the ordinary |", "|" + "---|" * (len(col) + 2)]
    for k, o in g.items(): md += [f"| {k}: votes | " + " | ".join(str(o[str(y)]["votes"]) for y in col) + " | |", f"| {k}: whole | " + " | ".join(f(o[str(y)]["whole"]) for y in col) + f" | {o['years follow the ordinary']} |", f"| ordinary day | " + " | ".join(str(o[str(y)]["ordinary"] or "") for y in col) + " | |", f"| {k}: whole less the year | " + " | ".join(f(o[str(y)]["less"]) for y in col) + " | |", f"| {k}: OWN | " + " | ".join(f(o[str(y)]["own"]) for y in col) + " | |"]
    md += [""] + [f"- {k}: {json.dumps(v, default=int)}" for k, v in O.items() if k != "table"]; (HERE / "look.md").write_text("\n".join(md) + "\n"); (HERE / "look.json").write_text(json.dumps(O, default=int) + "\n"); print("\n".join(md))
def test():
    i = pd.date_range("2018-01-01", periods=40); a = pd.Series(np.r_[np.linspace(10, 9, 25), 11, 10.5, 9.5, np.full(12, 9.4)], i); b = pd.Series(np.r_[np.linspace(10, 9, 25), 11, 11.5, 12, 12.5, np.full(11, 13.)], i); c = pd.DataFrame({"a": a, "b": b}); F, G, N = events(c, c.notna()); assert list(N.index[N.a]) == [i[25]] and list(F.index[F.a]) == [i[27]] and not G.a.any(), (F.a[F.a], N.a[N.a]); assert list(G.index[G.b])[0] == i[28] and not F.b.any(); c2 = c.copy(); c2.iloc[30:] *= 2; F2, G2, _ = events(c2, c.notna()); assert F2[:i[29]].equals(F[:i[29]]) and G2[:i[29]].equals(G[:i[29]]); print("failed known on its day, held on the third, later prices change nothing before: ok")
if __name__ == "__main__": {"test": test, "read": read}[sys.argv[1]]()
