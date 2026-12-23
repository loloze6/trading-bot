"""Does the best rule of buy_the_stops.py (hours, 2 ATR, held 24 h) stand up? Nothing here can replace it, nor choose anything: these are checks, to 2021-12-31 only.
  VENV_PYTHON robust.py fetch       hourly candles of every USDT pair Binance spot listed to 2021-12, those removed since included, into ~/binance_1h_all/ (outside git); resumes
  VENV_PYTHON robust.py run         -> robust.json
THE RULE CHECKED: an hourly close at or under (the highest price of the last 24 hours less 2 ATR of 20 days) buys at that close, sells 24 hours later; one entry until the price is back above.
WRITTEN BEFORE ITS RESULTS (2026-12-24, 00:19 Paris: commit aff9c22f01f). It stands if all four hold:
  A. OTHER COINS, DEAD ONES INCLUDED: our 25 coins are those still alive in 2026, and buying falls flatters survivors. The rule unchanged on the 50 most traded pairs of the day (last 30 days'
     value, listed 90 days at least; no currency, wrapped or leveraged token; WITHOUT our 25 coins, and without the 4 final coins, never read), 15 bps each way, funding, 1/50 of the money a coin;
     a pair whose bars stop is sold at its last close. Asked: t at least 2, and above 0 one hour late.
  B. NEIGHBOURS (BRIEFS rule 11): 1.33 and 2.67 ATR; held 16 and 32 h; the high of 16 and 32 h; ATR of 13 and 27 days. On Kraken (fast.py) and Binance. Asked: at least 12 of the 16 with t above 2, all above 0.
  C. NOT A FEW DAYS: without its 10 best days still above 0, on both venues; without March 2020 and May 2021, t above 2 on both.
  D. NOT JUST HOLDING COINS THAT ROSE: t above 2 once the days of holding are taken out (a straight line), on both.
ADDED after A to D were read (A failed: t 1.26), before these results (00:22 Paris: commit 491075155aa):
  E. A QUANTITY BOUGHT ONCE: fast.py keeps a position at constant size, so it buys all the way down and sells all the way up, for free. Here one quantity is bought and held to its exit, for both rules
     that passed on hours. Asked, the same bars as before: t 3.3 on Kraken for the rule itself.
  F. The other rule that passed on hours (2 ATR, held 4 h) through check A: asked t 2.5, not 2, because it is a second try at A.
- Expected of A to D: B and D hold; C is close; A is the real question: dead and small coins fall further, so weaker, t 1.5 to 3.
Why this can't leak: the pair list of a day uses values to the day before; the rule is buy_the_stops.hourly, tested there; files after 2021-12 are never fetched."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE), str(HERE.parents[1]), str(HERE.parent / "scales/share")]; DIR = Path.home() / "binance_1h_all"; FINAL = {"ICP", "CVX", "QNT", "MANA"}
def fetch():
    import io, os, zipfile; os.environ.setdefault("STUDY_CACHE", str(DIR)); import fetch_binance_daily as fb, cross_section_wide as cw
    DIR.mkdir(exist_ok=True); pairs = [p.split("/")[-2] for p in fb.ls("data/spot/monthly/klines/", "/")]; pairs = [p for p in pairs if p.endswith("USDT") and p.isascii() and cw.ok(p) and p[:-4] not in FINAL]
    def keys(p): return p, [k for k in fb.ls(f"data/spot/monthly/klines/{p}/1h/{p}-1h-20") if k.endswith(".zip") and k[-11:-4] <= "2021-12"]
    def month(k): z = zipfile.ZipFile(io.BytesIO(fb.get(f"https://data.binance.vision/{k}"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 2, 3, 4, 7]); return d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float)
    with ThreadPoolExecutor(32) as ex:
        todo = [(p, k) for p, k in ex.map(keys, [p for p in pairs if not (DIR / f"{p}.pkl").exists()]) if k]; print(len(pairs), "pairs ever;", len(todo), "to fetch,", sum(len(k) for _, k in todo), "months", flush=True); flat = [k for _, k in todo for k in k]; got = iter(ex.map(month, flat))
        for p, k in todo: d = pd.concat([next(got) for _ in k]); d.index = pd.to_datetime(d[0].astype("int64"), unit="ms"); d = d[~d.index.duplicated()].sort_index()[:"2021-12-31 23:59"]; d[[2, 3, 4, 7]].set_axis(["high", "low", "close", "value"], axis=1).astype("float64").to_pickle(DIR / f"{p}.pkl")
    print(len(list(DIR.glob("*.pkl"))), "pairs on disk")
def t(d): return round(float(d.mean() / d.std() * len(d) ** .5), 2)
def daily(pos, px, k=0): import fast; h, r, g, c, f, tr, n = fast.run(pos, px, k); day = lambda x: x.sum(axis=1).div(n).fillna(0).resample("D").sum(); a = day(g) - day(c) - day(f); w = day(r.where(px["close"].notna(), 0)); on = (h.abs().sum(axis=1).resample("D").sum() > 0).idxmax(); return a[on:], w[on:]
def held(pos, C, cost, n, late=0):
    """daily net of quantities bought once: a stretch of position 1 is one quantity, 1 / n of the money at its entry"""
    F = C.ffill(); alive = C[::-1].ffill()[::-1].notna(); h = pos.where(alive, 0).shift(1 + late).fillna(0) > 0; new = h & ~h.shift(1, fill_value=False); P = F.shift(1); base = P.where(new).ffill().where(h); end = h & ~h.shift(-1, fill_value=False); v = F / base; g = (F - P) / base
    net = g.where(h, 0) - cost * (new * 1.0 + v.where(end, 0).fillna(0)) - (.000237 / 24 * v).where(h, 0); return (net.sum(axis=1) / n).resample("D").sum(), v.where(end).stack() - 1
def others(hours=24):
    import fast, buy_the_stops as bs
    D = {f.stem[:-4]: pd.read_pickle(f) for f in sorted(DIR.glob("*.pkl")) if f.stem[:-4] not in fast.COINS}; assert not FINAL & set(D); px = {k: pd.DataFrame({c: d[k] for c, d in D.items()}).asfreq("1h") for k in ("high", "low", "close", "value")}; C = px["close"]; assert C.index[-1] < pd.Timestamp("2022")
    V = px["value"].resample("D").sum(min_count=1); big = V.rolling(30, min_periods=25).mean().where(V.notna().cumsum() > 90); top = (big.rank(axis=1, ascending=False) <= 50).shift(1, fill_value=False); member = top.reindex(C.index.normalize()).set_axis(C.index)
    pos = bs.hourly(px, 2, hours); start = (pos > 0) & (pos.shift(1, fill_value=0) == 0); keep = member.where(start).ffill().fillna(False).astype(bool); pos = pos.where(keep, 0); alive = C[::-1].ffill()[::-1].notna(); r = C.ffill().pct_change(fill_method=None).where(alive).fillna(0); first = top.any(axis=1).idxmax(); out = {}
    for lab, k in (("as decided", 0), ("one hour late", 1)):
        h = pos.where(alive, 0).shift(1 + k).fillna(0); q = h.diff().abs().fillna(0); net = h * r - q * 15e-4 - h * .000237 / 24; d = (net.sum(axis=1) / 50).resample("D").sum()[first:]; x = np.sign(h); i = ((x != x.shift()).cumsum()).where(x != 0); T = pd.concat([pd.Series(net[c].groupby(i[c]).sum().to_numpy(), dtype=float) for c in net if i[c].notna().any()])
        out[lab] = {"t": t(d), "sharpe": round(float(d.mean() / d.std() * 365 ** .5), 2), "by year": {int(y): round(float(v.mean() / v.std() * 365 ** .5), 2) for y, v in d.groupby(d.index.year) if v.std() > 0}, "trades": len(T), "days with an entry": int(((h > 0) & (h.shift(1) == 0)).any(axis=1).resample("D").max().sum()), "won, of 100": round(100 * float((T > 0).mean()), 1), "win / loss": round(float(T[T > 0].mean() / -T[T <= 0].mean()), 2), "after costs, bps": round(1e4 * float(T.mean()), 1), "worst trade, %": round(100 * float(T.min()), 1), "worst day, %": round(100 * float(d.min()), 1)}
    d, T = held(pos, C, 15e-4, 50); d = d[first:]; out["a quantity bought once"] = {"t": t(d), "worst trade, %": round(100 * float(T.min()), 1), "before costs, bps": round(1e4 * float(T.mean()), 1)}; out["pairs used"] = int(top.any().sum()); out["of them, bars stopped before the end of 2021"] = int((C.loc[:, top.any()].apply(pd.Series.last_valid_index) < pd.Timestamp("2021-12-31 20:00")).sum()); return out
def run():
    import fast, candles, buy_the_stops as bs
    P = {"Kraken": fast.panel("1h"), "Binance": candles.panel("1h")}; out = {"A other coins": others(), "B neighbours": {}, "C D the rule itself": {}}
    N = {"1.33 ATR": (1.33, 24, 24, 20), "2.67 ATR": (2.67, 24, 24, 20), "held 16 h": (2, 16, 24, 20), "held 32 h": (2, 32, 24, 20), "high of 16 h": (2, 24, 16, 20), "high of 32 h": (2, 24, 32, 20), "ATR of 13 days": (2, 24, 24, 13), "ATR of 27 days": (2, 24, 24, 27)}
    for v, px in P.items():
        for k, a in N.items(): out["B neighbours"][f"{k}, {v}"] = t(daily(bs.hourly(px, *a), px)[0])
        p = bs.hourly(px, 2, 24); d, w = daily(p, px); x = d.drop(d.nlargest(10).index); m = d[~d.index.strftime("%Y-%m").isin(["2020-03", "2021-05"])]; b = np.polyfit(w, d, 1)[0]; e = (1 + d).cumprod(); run_, r = fast.run(p, px)[:2]; byc = (run_ * r).sum(); mo = d.resample("ME").sum(); g = np.random.default_rng(0); B = mo.to_numpy()[g.integers(0, len(mo), (5000, len(mo)))]
        out["C D the rule itself"][v] = {"t": t(d), "t without its 10 best days": t(x), "t without March 2020 and May 2021": t(m), "t once holding is taken out": t(d - b * w), "months drawn again: below 0, of 100": round(100 * float((B.mean(1) <= 0).mean()), 2), "worst fall, %": round(100 * float((1 - e / e.cummax()).max()), 1), "worst days, %": {str(i.date()): round(100 * float(z), 1) for i, z in d.nsmallest(5).items()}, "best days, %": {str(i.date()): round(100 * float(z), 1) for i, z in d.nlargest(5).items()}, "share of the days in a position, %": round(100 * float((d != 0).mean()), 1), "gain a year, % of the account": round(100 * float(d.mean() * 365), 1), "coins that earned": f"{int((byc > 0).sum())} of {int((byc != 0).sum())}", "largest coin's share of the gain": round(float(byc.max() / byc.sum()), 2)}
    a, n, c = out["A other coins"], list(out["B neighbours"].values()), out["C D the rule itself"].values(); out["holds"] = {"A": bool(a["as decided"]["t"] >= 2 and a["one hour late"]["sharpe"] > 0), "B": bool(sum(x > 2 for x in n) >= 12 and min(n) > 0), "C": bool(all(x["t without its 10 best days"] > 0 and x["t without March 2020 and May 2021"] > 2 for x in c)), "D": bool(all(x["t once holding is taken out"] > 2 for x in c))}
    (HERE / "robust.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
def more():
    """E and F"""
    import fast, candles, buy_the_stops as bs
    out = {"F 2 ATR, 4 h, other coins": others(4), "E a quantity bought once": {}}
    for v, px in (("Kraken", fast.panel("1h")), ("Binance", candles.panel("1h"))):
        C = px["close"]; n = (C.ffill().notna() & C[::-1].ffill()[::-1].notna()).sum(axis=1).resample("D").mean()
        for h in (4, 24):
            for l in (0, 1): d, T = held(bs.hourly(px, 2, h), C, fast.COST, 1, l); d = d / n; d = d[(d != 0).idxmax():]; out["E a quantity bought once"][f"{h} h, {v}" + (", an hour late" if l else "")] = {"t": t(d), "sharpe": round(float(d.mean() / d.std() * 365 ** .5), 2), "by year": {int(y): round(float(q.mean() / q.std() * 365 ** .5), 2) for y, q in d.groupby(d.index.year)}, "a trade before costs, bps": round(1e4 * float(T.mean()), 1)}
    (HERE / "robust_more.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1)); print(json.dumps(others(24)["a quantity bought once"]))
if __name__ == "__main__": {"fetch": fetch, "run": run, "more": more}[sys.argv[1]]()
