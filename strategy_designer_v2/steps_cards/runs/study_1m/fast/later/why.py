"""Looks 2, 4, 5, 6, 8 (RUN.md): when; new supply; who buys; what the moves follow; what the bot did.   VENV_PYTHON -W ignore later/why.py   -> later/tables/why.json
Why this can't leak: descriptions of years that are over (observation, BRIEFS.md rule 19); nothing here is a signal."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE)]
import fast, time_coins_lib as L
OLD = ["BTC", "ETH", "LTC", "XRP", "BCH", "XMR", "ZEC"]; YS = (2022, 2023, 2024, 2025, 2026); out = {}; px = fast.panel("1d", observe=True); C = px["close"].ffill(); r = C.pct_change(fill_method=None)["2022":"2026-08-31"]; LAT = [c for c in C if c not in OLD]; O5 = ["ETH", "LTC", "XRP", "BCH"]; G = {"BTC": ["BTC"], "ETH LTC XRP BCH": O5, "XMR ZEC": ["XMR", "ZEC"], "later 18": LAT}
def show(n, t, d=2): t = pd.DataFrame(t); print("\n" + n + "\n", t.map(lambda x: round(x, d) if isinstance(x, (float, np.floating)) else x).to_string()); out[n] = json.loads(t.map(lambda x: round(float(x), 4) if isinstance(x, (float, np.floating)) else x).to_json(orient="index"))
# 2. when
q = np.log1p(r).resample("QS").sum(min_count=60); lb = q.sub(q.BTC, axis=0) * 100; show("2. Gain less BTC's by quarter, in logs x 100: middle later coin; later coins above BTC", {str(i.date())[:7]: {"middle later": lb.loc[i, LAT].median(), "average later": lb.loc[i, LAT].mean(), "above BTC": f"{int((lb.loc[i, LAT] > 0).sum())} of {int(lb.loc[i, LAT].notna().sum())}", "ETH LTC XRP BCH": lb.loc[i, O5].mean()} for i in q.index}, 0)
rat = np.log(C["2022":"2026-08-31"]).sub(np.log(C.BTC["2022":"2026-08-31"]), axis=0); show("2. Month of the coin's highest price in BTC, from 2022, and % of it lost by 2026-08", {c: {"top": str(rat[c].idxmax())[:7], "lost, %": 100 * (1 - np.exp(rat[c].iloc[-1] - rat[c].max()))} for c in O5 + ["XMR", "ZEC"] + LAT}, 0)
# 4. supply
def sup(c, d): return next((x for x in L.pages[d] if x["symbol"].upper() == c and x["price"] and (pd.isna(C[c].get(d, np.nan)) or abs(x["price"] * (1000 if c == "PEPE" and C[c].get(d) / x["price"] > 100 else 1) / C[c].get(d) - 1) < .1)), None)
ds = sorted(L.pages); at = {y: min(d for d in ds if d.year == y and d.month == 1) for y in YS} | {2027: max(ds)}; T = {}
for c in O5 + ["BTC", "XMR", "ZEC"] + LAT:
    s = {y: sup(c, d) for y, d in at.items()}; T[c] = {str(y): 100 * (s[y + 1 if y < 2026 else 2027]["circulatingSupply"] / s[y]["circulatingSupply"] - 1) if s[y] and s[y + 1 if y < 2026 else 2027] else np.nan for y in YS}; T[c]["share out, 2025-01"] = 100 * s[2025]["circulatingSupply"] / (s[2025]["maxSupply"] or s[2025]["totalSupply"]) if s[2025] else np.nan
show("4. New coins in circulation, % over the year (2026: to August)", pd.DataFrame(T).T, 1); T = pd.DataFrame(T).T; ga = pd.DataFrame({str(y): (1 + r.loc[str(y)]).prod().where(r.loc[str(y)].notna().sum() > (300 if y < 2026 else 0)) - 1 for y in YS})
show("4. Later coins: loss of price, and of the whole worth, % (logs), middle coin", {str(y): {"price": 100 * np.log1p(ga.loc[LAT, str(y)]).median(), "new supply": 100 * np.log1p(T.loc[LAT, str(y)] / 100).median(), "worth": 100 * (np.log1p(ga.loc[LAT, str(y)]) + np.log1p(T.loc[LAT, str(y)] / 100)).median(), "link of supply with price, ranks": ga.loc[LAT, str(y)].rank().corr(T.loc[LAT, str(y)].rank())} for y in YS}, 2)
# 5. who buys
pn = lambda c: next(p for p in ("1000" + c + "USDT", c + "USDT") if p in L.P["close"]); sn = lambda c: c + "USDT" if c + "USDT" in L.S["close"] else None
def money(k, c, y, w): t = L.P if k == "perp" else L.S; n = pn(c) if k == "perp" else sn(c); return float(t[w][n][str(y)].sum()) if n in t[w] else 0.
W = {}
for g, cs in G.items():
    for y in YS:
        pv, sv, pb, sb = ([money(k, c, y, w) for c in cs] for k, w in (("perp", "value"), ("spot", "value"), ("perp", "buy"), ("spot", "buy"))); f = [36500 * L.F[pn(c)][str(y)].mean() for c in cs if pn(c) in L.F]; ow = [L.OI[pn(c)].get(d.replace(day=1), np.nan) / x["worth"] for c in cs for d, x in ((at[y], sup(c, at[y])),) if x and pn(c) in L.OI]; days = 243 if y == 2026 else 365
        W[f"{g}, {y}"] = {"money a day, spot, $m": sum(sv) / days / 1e6, "money a day, perpetual, $m": sum(pv) / days / 1e6, "perpetual part, middle coin": np.median([a / (a + b) for a, b in zip(pv, sv) if a]), "bought less sold on spot, % of money, middle": np.median([100 * (2 * a / b - 1) for a, b in zip(sb, sv) if b]) if any(sv) else np.nan, "same, perpetual": np.median([100 * (2 * a / b - 1) for a, b in zip(pb, pv) if b]), "funding a year, %, middle": np.nanmedian(f), "open to worth in January, %, middle": 100 * np.nanmedian(ow) if len(ow) else np.nan}
show("5. Who trades (Binance)", W and pd.DataFrame(W).T, 2)
h = fast.panel("1h", observe=True)["close"]; hr = np.log(h).diff()["2022":"2026-08-31"]; show("5. Gain a year by hours (UTC), logs x 100, average coin of the group", {f"{g}, {y}": {n: 100 * hr.loc[str(y), cs][(hr.loc[str(y)].index.hour >= a) & (hr.loc[str(y)].index.hour < a + 8)].sum().mean() for n, a in (("00-08", 0), ("08-16", 8), ("16-24", 16))} for g, cs in G.items() for y in YS}, 0)
# 6. follow
F6 = {}
for g, cs in G.items():
    for y in YS:
        x = r.loc[str(y)]; a, b, o, sw = [], [], [], []
        for c in cs:
            z = pd.concat({"c": x[c], "b": x.BTC, "m": x[[k for k in LAT if k != c]].mean(axis=1)}, axis=1).dropna()
            if len(z) < 100: continue
            a.append(z.c.corr(z.b) ** 2 if c != "BTC" else np.nan); b.append(z.c.corr(z.m) ** 2); o.append(z.c.cov(z.b) / z.b.var()); sw.append(100 * z.c.std())
        F6[f"{g}, {y}"] = {"moves shared with BTC, of 100": 100 * np.nanmean(a) if g != "BTC" else np.nan, "shared with the average later coin, of 100": 100 * np.mean(b), "move for 1 % of BTC": np.mean(o), "daily swing, %": np.mean(sw)}
show("6. What the daily moves follow", pd.DataFrame(F6).T, 1)
# 8. the bot
b = pd.read_csv(HERE.parent / "bot_positions_from_2022.csv.gz", parse_dates=["day"]); b["y"] = b.day.dt.year; ret = r.stack().rename("r"); d = b.groupby(["day", "coin", "y"], as_index=False)[["held", "gross", "traded"]].sum(); d["g"] = d.coin.map({c: g for g, cs in G.items() for c in cs}); d["side"] = np.where(d.held > 0, "long", "short"); B = {}
for (g, y), x in d.groupby(["g", "y"]):
    n = x.day.nunique() * x.coin.nunique(); B[f"{g}, {y}"] = {"bps a dollar traded": 1e4 * x.gross.sum() / x.traded.sum(), "earned while long, points a coin": 100 * x[x.held > 0].gross.sum() / x.coin.nunique(), "while short": 100 * x[x.held <= 0].gross.sum() / x.coin.nunique(), "days long, of 100": 100 * (x.held > .02).mean(), "average size long": x.held[x.held > .02].mean()}
show("8. The bot", pd.DataFrame(B).T, 1)
S8 = {}
for g, cs in G.items():
    for y in YS:
        k = np.log(C[cs].loc[str(y)]); w = (k - k.shift(10)); m20 = C[cs].rolling(20).mean(); up = (C[cs] > m20) & (C[cs].shift(1) <= m20.shift(1)); nx = np.log(C[cs].shift(-10) / C[cs]).loc[str(y)].where(up.loc[str(y)]).loc[:"2026-08-21"]; S8[f"{g}, {y}"] = {"10-day rises over 20 %, of 100 days": 100 * float((w > np.log(1.2)).sum().sum() / w.notna().sum().sum()), "crossings above the 20-day average, a coin": float(up.loc[str(y)].sum().mean()), "the 10 days after one, %": 100 * float(nx.stack().mean()), "error": 100 * float(nx.stack().std() / nx.stack().size ** .5), "rose over 10 %, of 100": 100 * float((nx.stack() > np.log(1.1)).mean()), "best 5 days of the year, %": 100 * float(np.log1p(r[cs].loc[str(y)]).apply(lambda s: s.nlargest(5).sum()).mean())}
show("8. Rises to catch", pd.DataFrame(S8).T, 1)
(HERE / "tables/why.json").write_text(json.dumps(out, indent=1) + "\n")
