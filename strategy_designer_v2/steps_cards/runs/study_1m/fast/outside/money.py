"""Dig 6, third question (b): is there a free, dated measure of MONEY COMING INTO CRYPTO that parts 2023-24 from 2025-26, and was it known at the time? AN OBSERVATION; no rule.   VENV_PYTHON outside/money.py fetch | read -> outside/money.json, outside/money.md
Written before any figure was put beside a price (2026-12-24). 2018 to 2026-08-31; later days, when a source sends them, are cut on reading.
SOURCES, and when a figure counts as KNOWN (day D ends at 24:00 UTC):
 dollars     dollars held as stablecoins, all kinds tied to the dollar, all chains (stablecoins.llama.fi, stamped D 00:00): from D+1 00:00. On the chains it is public at once; THE CATCH: the site rebuilds its history (a coin added later is added to the past), so what was on the page that day is not on file; Tether and USDC, always there, are most of it.
 funds       net money into the US bitcoin funds, and the ether ones (farside.co.uk), from 2024-01-11 and 2024-07-23, millions of $: the day's sum is complete the next morning: counted from D+1 12:00, read at D+2 00:00.
 traded      dollars traded a day on Binance, our 25 coins, spot, and perpetuals from 2020 (data.binance.vision, 1-day candles): from D+1 00:00.
 contracts   open contracts in dollars, our 25 coins (Binance's archive, on file in rise's cache, from 2021-12): from D+1 00:00.
 on chains   dollars traded on exchanges that live on the chains (api.llama.fi): from D+1 00:00, same catch.
AVERAGE COIN: our coins, daily close to close, 00:00 UTC, 4 at least. LESS BTC: its move less BTC's (F1: do the others fall behind when less money comes?).
1 BY YEAR AND QUARTER: change of the dollars held (bn, %), money into funds (bn), traded a day (bn), contracts at the end (bn, and change in contracts counted in COINS, i.e. with the price taken out), beside BTC, the average coin, the middle coin. DOES IT PART 2023-24 from 2025-26? Yes for a measure if both good years are on one side of both weak ones; 2022 shown too. With 5 measures, luck parts two pairs one time in 3 each: so this alone is a description.
2 WAS IT A SIGN: growth over the last 30 days (dollars, traded: log change of the 30-day sum; contracts: change in coins; funds: sum over 30 days in units of its own spread), known then, against the average coin's and the less-BTC move of the next 7 and 30 days; the average coin's own last 30 days taken out by one regression by period. Errors by slides, whole period. PERIODS: 2018-21 and 2022-26, each year of the second.
  MARK, for dollars, traded, on chains (the three that go back): the same sign in both periods, 2 errors in each, for the average coin at 30 days. The others have no old years: shown, no mark.
3 WHO GOES FIRST: link of the last 30 days' price move with the NEXT 30 days' growth of each measure, beside 2: does the money follow the price?   For funds by 5 days too.
4 MONEY FOR EACH COIN: dollars held over the number of dollar perpetuals of Binance in January (F1's counts), by year.
GUESSES: the dollars held grew in 2024 AND 2025, so they do not part the years; the funds took money in 2025 too, less; money follows price more than it leads; contracts in coins say nothing; dollars for each coin fell from 2023 on, which fits F1 but is one number a year.
Why this can't leak: the known hours above; growth ends at the last known day; what follows starts there. Rebuilt histories are the one doubt, said above."""
import io, json, re, sys, zipfile
from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
import fetch as F
HERE = Path(__file__).resolve().parent; D = F.D; LAST = pd.Timestamp("2026-08-31"); rng = np.random.default_rng(11); YS = (2022, 2023, 2024, 2025, 2026)
def day1(a):
    kind, s, m = a; b = F.get(f"https://data.binance.vision/data/{'spot' if kind == 'spot' else 'futures/um'}/monthly/klines/{s}/1d/{s}-1d-{m}.zip", 1)
    if b is None: return None
    z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), header=None, usecols=[0, 4, 7], low_memory=False).apply(pd.to_numeric, errors="coerce").dropna(); t = x[0].where(x[0] < 1e14, x[0] / 1000); return kind, s, pd.DataFrame({"close": x[4].to_numpy(), "money": x[7].to_numpy()}, pd.to_datetime(t, unit="ms").dt.normalize())
def fetch():
    q = lambda x: pd.Series(x).sort_index(); s = q({pd.Timestamp(int(r["date"]), unit="s"): float(r["totalCirculatingUSD"]["peggedUSD"]) for r in json.loads(F.get("https://stablecoins.llama.fi/stablecoincharts/all")) if "peggedUSD" in r["totalCirculatingUSD"]}); d = q({pd.Timestamp(int(a), unit="s"): float(b) for a, b in json.loads(F.get("https://api.llama.fi/overview/dexs?excludeTotalDataChart=false&excludeTotalDataChartBreakdown=true"))["totalDataChart"]}); fl = {}
    for n, u in (("btc", "bitcoin-etf-flow-all-data"), ("eth", "ethereum-etf-flow-all-data")):
        h = F.get(f"https://farside.co.uk/{u}/").decode("utf8", "ignore"); o = {}
        for row in re.findall(r"<tr.*?</tr>", h, re.S):
            c = [re.sub(r"<[^>]*>|&nbsp;|\s+", " ", x).strip() for x in re.findall(r"<td.*?</td>", row, re.S)]
            if c and re.fullmatch(r"\d{2} \w{3} \d{4}", c[0]):
                v = c[-1].replace(",", ""); v = -float(v[1:-1]) if v.startswith("(") else float(v) if re.fullmatch(r"-?[\d.]+", v) else np.nan; o[pd.Timestamp(c[0])] = v
        fl[n] = q(o)
    jobs = [("spot", F.sym(c) if False else c + "USDT", str(m)) for c in F.COINS for m in pd.period_range("2017-10", "2026-08", freq="M")] + [("perp", ("1000PEPE" if c == "PEPE" else c) + "USDT", str(m)) for c in F.COINS for m in pd.period_range("2020-01", "2026-08", freq="M")]
    with ThreadPoolExecutor(24) as ex: got = [g for g in ex.map(day1, jobs) if g is not None]
    K = {}
    for kind in ("spot", "perp"):
        for col in ("close", "money"): K[kind, col] = pd.DataFrame({s: pd.concat([x[col] for k, z, x in got if k == kind and z == s]).groupby(level=0).last() for s in sorted({z for k, z, _ in got if k == kind})})[:LAST]
    pd.to_pickle({"dollars": s[:LAST], "chains": d[:LAST], "funds": {k: v[:LAST] for k, v in fl.items()}, **K}, D / "money.pkl"); print("dollars", len(s[:LAST]), "chains", len(d[:LAST]), {k: (len(v[:LAST]), str(v.index[0])[:10], int(v.isna().sum()), round(float(v[:LAST].sum()))) for k, v in fl.items()}, {k: v.shape for k, v in K.items()})
def read():
    d = pd.read_pickle(D / "money.pkl"); ix = pd.date_range("2017-12-01", LAST); C = d["spot", "close"].reindex(ix); r = C.pct_change(fill_method=None); a = r.mean(axis=1).where(r.notna().sum(axis=1) >= 4); L = np.log1p(a.fillna(0)).cumsum(); LB = np.log(C["BTCUSDT"]); W = {}
    oi = pd.DataFrame({c: pd.read_pickle(f"/root/cache/rise/metrics_{c}.pkl")[["oi_usd", "oi"]].stack() for c in F.COINS}); dl = pd.read_pickle(D / "money.pkl")["dollars"].reindex(ix).ffill(limit=5); ch = d["chains"].reindex(ix); sp, pe = (d[k, "money"].reindex(ix).sum(axis=1, min_count=1) for k in ("spot", "perp")); fb, fe = (d["funds"][k].reindex(ix) for k in ("btc", "eth")); ous = oi.xs("oi_usd", level=1).groupby(lambda t: t.normalize()).last().reindex(ix); oco = oi.xs("oi", level=1).groupby(lambda t: t.normalize()).last().reindex(ix); usd = ous.sum(axis=1, min_count=15)
    cc = np.log(oco).diff().clip(-.5, .5).mean(axis=1).where(oco.notna().sum(axis=1) >= 15); O = {}
    def line(i):
        x = ix[i]; p, q = x[0] - pd.Timedelta("1D"), x[-1]; g = lambda s: float(s[q] / s[p] - 1) * 100 if p in s.index and s[p] == s[p] else np.nan; full = [c for c in C if C[c].get(p) == C[c].get(p) and C[c].get(q) == C[c].get(q)]
        return {"BTC %": g(C["BTCUSDT"]), "average coin, sum of daily %": float(100 * a[i].sum()), "middle coin %": float(np.median([g(C[c]) for c in full])), "dollars held, bn": float((dl[q] - dl[p]) / 1e9), "dollars held, %": g(dl), "into funds, bn": float((fb[i].sum() + fe[i].sum()) / 1e3) if q >= pd.Timestamp("2024-01-11") else np.nan, "traded spot, bn a day": float(sp[i].mean() / 1e9), "traded perpetuals, bn a day": float(pe[i].mean() / 1e9), "contracts at the end, bn": float(usd[i].dropna().iloc[-1] / 1e9) if usd[i].notna().any() else np.nan, "contracts in coins, %": float(100 * cc[i].sum()) if cc[i].notna().sum() > 60 else np.nan, "on chains, bn a day": float(ch[i].mean() / 1e9)}
    O["years"] = {str(y): line(ix.year == y) for y in range(2018, 2027)}; Q = ix.to_period("Q"); O["quarters"] = {str(k): line(Q == k) for k in sorted(set(Q[(ix >= "2022")]))}; tab = lambda o, n0: "| " + n0 + " | " + " | ".join(next(iter(o.values()))) + " |\n|" + "---|" * 12 + "\n" + "\n".join(f"| {k} | " + " | ".join("" if x != x else f"{x:,.1f}" if abs(x) < 10 else f"{x:,.0f}" for x in v.values()) + " |" for k, v in o.items()) + "\n"
    y = O["years"]; O["parts 2023-24 from 2025-26"] = {k: (min(y["2023"][k], y["2024"][k]) > max(y["2025"][k], y["2026"][k]) or max(y["2023"][k], y["2024"][k]) < min(y["2025"][k], y["2026"][k])) if y["2023"][k] == y["2023"][k] else "no 2023" for k in y["2022"]}; qf = pd.DataFrame(O["quarters"]).T; O["quarters, link with the average coin: same quarter, the next"] = {k: [round(float(qf[k].corr(qf["average coin, sum of daily %"])), 2), round(float(qf[k].corr(qf["average coin, sum of daily %"].shift(-1))), 2)] for k in ("dollars held, %", "into funds, bn", "traded spot, bn a day", "contracts in coins, %", "on chains, bn a day")}
    T = "Observed: proves nothing alone.\n\n**1 By year** (2026 to August)\n\n" + tab(y, "Year") + "\n**By quarter**\n\n" + tab(O["quarters"], "Quarter") + f"\nOn one side in both good years, on the other in both weak ones: {O['parts 2023-24 from 2025-26']}\n\nQuarters, link with the average coin's sum, same quarter and next (19 quarters; error 0.23): {O['quarters, link with the average coin: same quarter, the next']}\n"
    lg = lambda s: np.log(s.rolling(30, min_periods=25).mean() / s.rolling(30, min_periods=25).mean().shift(30)); f0 = (fb.fillna(0) + fe.fillna(0)).where(ix >= "2024-01-11"); G = {"dollars held": np.log(dl / dl.shift(30)), "traded, spot": lg(sp), "on chains": lg(ch), "contracts in coins": cc.rolling(30, min_periods=25).sum(), "into funds": f0.rolling(30).sum(), "into funds, 5 days": f0.rolling(7).sum()}; lag = {"into funds": 1, "into funds, 5 days": 1}
    def slide(x, z):
        q = (x.notna() & z.notna()).to_numpy(); u, v = x.to_numpy()[q], z.to_numpy()[q]
        if len(u) < 150: return None
        k = np.corrcoef(u, v)[0, 1]; return [round(float(k), 2), round(float(k / np.std([np.corrcoef(np.roll(u, i), v)[0, 1] for i in rng.integers(30, len(u) - 30, 500)])), 1)]
    def clear(x, o):
        q = x.notna() & o.notna(); X = np.c_[np.ones(q.sum()), o[q]]; e = x.copy() * np.nan; e[q] = x[q] - X @ np.linalg.lstsq(X, x[q], rcond=None)[0]; return e
    PER = {"2018-21": (ix >= "2018-03") & (ix < "2021-12"), "2022-26": ix >= "2022"} | {str(k): ix.year == k for k in YS}; f = lambda v: f"{v[0]:+.2f} ({v[1]:+.1f})" if v else ""; own = L - L.shift(30); dif = L - LB; rows = []; O["2 sign"] = {}; O["3 follows"] = {}
    for n, g in G.items():
        k = g.shift(lag.get(n, 0))
        for w, tgt in (("average coin", L), ("less BTC", dif)):
            for h in (7, 30): o = {p: slide(clear(k[m], own[m]), (tgt.shift(-h) - tgt)[m]) for p, m in PER.items()}; O["2 sign"][f"{n}|{w}|{h}"] = o; rows.append(f"| {n} | {w}, next {h} days | " + " | ".join(f(v) for v in o.values()) + " |")
    T += "\n**2 Last 30 days' growth against the next move** (own last 30 days taken out; errors by slides)\n\n| Measure | Of what | " + " | ".join(PER) + " |\n|" + "---|" * 9 + "\n" + "\n".join(rows) + "\n"; rows = []
    for n, g in G.items(): h = 7 if "5 days" in n else 30; o = {p: slide((L - L.shift(h))[m], g.shift(-h)[m]) for p, m in PER.items()}; s = {p: slide((L - L.shift(h))[m], g[m]) for p, m in PER.items()}; O["3 follows"][n] = {"same": s, "after": o}; rows += [f"| {n} | same days | " + " | ".join(f(v) for v in s.values()) + " |", f"| {n} | after the price | " + " | ".join(f(v) for v in o.values()) + " |"]
    T += "\n**3 The price's last 30 days against the measure's same 30 days, and its next 30** (funds, 5 days: a week)\n\n| Measure | | " + " | ".join(PER) + " |\n|" + "---|" * 9 + "\n" + "\n".join(rows) + "\n"
    ok = lambda n: bool((u := O["2 sign"][f"{n}|average coin|30"]) and u["2018-21"] and u["2018-21"][0] * u["2022-26"][0] > 0 and min(abs(u["2018-21"][1]), abs(u["2022-26"][1])) >= 2); O["marks"] = {n: ok(n) for n in ("dollars held", "traded, spot", "on chains")}; T += f"\nMARKS: {O['marks']}\n"; (HERE / "money.json").write_text(json.dumps(O, indent=1, default=float) + "\n"); (HERE / "money.md").write_text(T); print(T)
if __name__ == "__main__": {"fetch": fetch, "read": read}[sys.argv[1]]()
