"""One way to judge any fast idea (15 minutes to 1 day), the same for the three directions of the second wave (scales, learning, crowd).
  import fast;  px = fast.panel("4h");  fast.judge(pos, px, "name")       pos: a frame (bar's start x coin) of positions in [-1, 1]
What it does
- panel(bar): the 25 research coins on the prices the bot trades (joined: Kraken spot, then Kraken Futures from 2022-03), each after its first 90 days, with
  open, high, low, close, volume. Bars of 2h and 8h are built from the hours. **It stops at 2021-12-31.** Other frames of closes can be judged too: panel_from(close).
- panel(bar, final="name"): 2022-01-01 to 2026-08-31, for the one final candidate of a direction: it writes final_reads/<name>.json and refuses a second time. Earlier
  bars are given for the warm-up of a signal; judge() counts only the days from 2022.
- panel(bar, late=True): ONLY for ideas that need data starting after 2021 (forced closures, open positions): judged on 2022-01-01 to 2024-12-31;
  with final="name" too: 2025-01-01 to 2026-08-31, once. An idea that can be measured to 2021 never uses it.
- panel(bar, observe=True): 2022-01-01 to 2026-08-31, to OBSERVE (BRIEFS.md rule 19, the operator, 2026-12-24). Free to look at again; what is seen there proves nothing alone.
- judge: a position decided at a bar's close earns from the next bar, equal money a coin over the coins open that bar; 9.5 bps on every dollar traded; funding.
  A coin with no bar keeps its position (also when one bar late: it waits for a price). Not charged: the small trades that keep positions equal (always long: 4.8 % of the account a year at 1h,
  2.1 at 4h, 0.9 at 1d; measured by the checker): name them for any idea that holds for days. In the same way a position kept at constant size buys all the way
  down in a fall, for free: a rule that buys falls also shows its result with a quantity bought once. No borrowing: size 1 = all the money when every coin is at 1. It gives the same with one bar of delay: a gain that dies
  there is mostly the bounce of the last trade between buyers' and sellers' price, not a bet.
- "at the maker cost, ONLY IF FILLED": the same trades at 2 bps a side. Not a result: it supposes every resting order is filled at the close, which a market does not grant. It says
  which ideas fail on the fee alone, to hand to direction 5 (limit orders), which tests the fills.
- A TRADE = a stretch with a position of one sign on one coin. RIGHT = the stretch gained before costs. CAPTURED = gain before costs / sum of |position| x |move|.
- "average win / average loss": a rule seldom right pays if its wins are large enough: with R times larger wins, being right more than 1 time in 1 + R is enough.
- beside the bot: each side over its past swing (90 days; for the idea the larger of 90 days and its whole past, so a rule that slept is not made huge when it wakes); a quarter of the risk to the idea, three quarters to the bot's replay (bot_daily.csv.gz: spot to 2021, traded prices from 2022, 9.5 bps x 0.82, funding).
Why this can't leak: the position is shifted one bar before it earns; no date after 2026-08-31 is read; the signal itself is the caller's duty: at a bar's close, only
what was known then, an outside feed at the time it was published."""
import json, os, sys, time
from pathlib import Path
os.environ["PRICE_SERIES"] = "joined"
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import cross_section as cs
COINS = cs.cn.common_record_coins(); CHOOSE, FIRST, END = "2021-12-31", "2022-01-01", "2026-08-31"; LATE, LATE_FIRST = "2024-12-31", "2025-01-01"; COST, MAKER = 9.5e-4, 2e-4; H = {"15min": .25, "1h": 1, "2h": 2, "4h": 4, "8h": 8, "1d": 24}
AGG = {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
def panel(bar, final=None, coins=None, late=False, observe=False):
    assert not (observe and (final or late)); z, a = (END, FIRST) if observe else (LATE, FIRST) if late else (CHOOSE, None)
    assert bar in ("1h", "2h", "4h", "8h", "1d"), "no 15-minute prices here: scales/share/candles.py, or panel_from with true 15-minute closes"
    if final:
        f = HERE / "final_reads" / f"{final}.json"; f.parent.mkdir(exist_ok=True); assert not f.exists(), f"{final}: 2022 on was already read ({f})"
        f.write_text(json.dumps({"name": final, "bar": bar, "read_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}) + "\n"); z, a = END, (LATE_FIRST if late else FIRST)
    out = {k: {} for k in AGG}
    for c in coins or COINS:
        src = bar if bar in ("1h", "4h", "1d") else "1h"; f = cs.LOCAL / f"joined/kraken_{c}USD_{src}.csv"
        if not f.exists(): continue
        d = pd.read_csv(f, usecols=["timestamp", *AGG]); d.index = pd.to_datetime(d.timestamp); d = d[~d.index.duplicated()][list(AGG)]
        if src != bar: d = d.resample(bar).agg(AGG).dropna(subset=["close"])
        d = d[d.index[0] + pd.Timedelta("90D"):z + " 23:59"]
        for k in AGG: out[k][c] = d[k]
    p = {k: pd.DataFrame(v).asfreq(bar) for k, v in out.items()}; p = {k: v["2016":] for k, v in p.items()}; p["bar"], p["from"], p["read"] = bar, a, (f"{a[:4]} on, once" if final else "2022 to 2026-08, observed: proves nothing alone" if observe else "2022 to 2024 (late data)" if late else "to 2021"); return p
def panel_from(close, bar): close = close[:CHOOSE]; return {"close": close.asfreq(bar), "bar": bar, "from": None, "read": "to 2021"}
sh = lambda d: round(float(d.mean() / d.std() * 365 ** .5), 2) if d.std() > 0 else None
def run(pos, px, delay=0, cost=COST):
    C = px["close"]; pos = pos.reindex(index=C.index, columns=C.columns); seen = C.notna(); live = C.ffill().notna() & (C[::-1].ffill()[::-1].notna()); r = C.ffill().pct_change(fill_method=None).where(live).fillna(0)
    w = pos.clip(-1, 1).fillna(0).where(seen).ffill().fillna(0).shift(delay).fillna(0).where(seen).ffill().fillna(0).where(live, 0); h = w.shift(1).fillna(0); n = live.sum(axis=1).replace(0, np.nan); t = h.diff().abs().fillna(h.abs())
    F = cs.funding(pd.date_range(C.index[0].normalize(), C.index[-1].normalize()), list(C.columns)); F.index.name = None; F = F.reindex(C.index.normalize()).set_axis(C.index); F = F.fillna((h > 0) * .000237) * H[px["bar"]] / 24     # no rate on file: a long pays the usual one, a short receives nothing
    g, c, f = h * r, t * cost, h * F; a = px["from"]
    if a: h, r, g, c, f, t, n = (x[a:] for x in (h, r, g, c, f, t, n))
    return h, r, g, c, f, t, n
def fall(d, m): e = np.cumsum(np.log(np.maximum(1 + d * m, 1e-6))); return float(1 - np.exp((e - np.maximum(np.maximum.accumulate(e), 0)).min()))
def distance(d):
    """How far from the operator's 2 % a day (a compass, no bar): the compounded gain a day at a 20 % worst fall, and at the size that grows most, with the fall that size had. The size is chosen knowing these days: flattering."""
    a = d.dropna().to_numpy(float); grow = lambda m: float(np.log(np.maximum(1 + a * m, 1e-6)).mean()); lo, hi = 0.0, 1e4
    if a.mean() <= 0: return {"no gain": True}
    for _ in range(50): m = (lo + hi) / 2; lo, hi = (m, hi) if fall(a, m) < .2 else (lo, m)
    G = np.geomspace(1e-3, 1e4, 1500); k = G[int(np.argmax([grow(m) for m in G]))]; r = lambda m: round(100 * float(np.expm1(grow(m))), 3)
    return {"a day at a 20 % fall, %": r(lo), "share of 2 %": f"{50 * r(lo):.1f} %", "size there": round(lo, 2), "a day at the size that grows most, %": r(k), "its worst fall, %": round(100 * fall(a, k))}
def share_signal(name, way, px, hours, size=None, folder="."):
    """The common format, for crossings: <folder>/signals/<name>.csv.gz, one row a change: known_at (when it can be used: the bar's CLOSE, UTC), coin, way (-1 to 1, 0 = the signal ends),
    hours (how long it is meant to hold), size (expected |move| over them, a fraction, if known). `way` is stamped by the bar's start, as in judge(). Days to 2021 only (late data: to 2024)."""
    w = way.fillna(0); ch = w.ne(w.shift().fillna(0)); x = w.where(ch).stack().rename("way").reset_index(); x.columns = ["known_at", "coin", "way"]
    if size is not None: x["size"] = size.stack().reindex(pd.MultiIndex.from_arrays([x.known_at, x.coin])).to_numpy()
    x["known_at"] += pd.Timedelta(hours=H[px["bar"]]); x["hours"] = hours; f = Path(folder) / "signals"; f.mkdir(parents=True, exist_ok=True); x.to_csv(f / f"{name}.csv.gz", index=False, float_format="%.5g"); return len(x)
def judge(pos, px, name, save=True, delays=(0, 1), verbose=True):
    out = {"name": name, "bar": px["bar"], "read": px.get("read", "to 2021")}
    for k in delays:
        h, r, g, c, f, t, n = run(pos, px, k); day = lambda x: x.sum(axis=1).div(n).fillna(0).resample("D").sum(); d = day(g) - day(c) - day(f); on = h.abs().sum(axis=1).resample("D").sum() > 0
        if not on.any(): out["no trade"] = True; break
        d = d[on.idxmax():]; b = d - 0; s = np.sign(h); T = []
        first, last = s != s.shift(), (s != s.shift(-1)) & s.shift(-1).notna(); net = g - f - (h.abs() * COST).where(first, c) - (h.abs() * COST).where(last, 0)     # a trade pays its own way in AND out (fixed 2026-12-24: the way out was left out)
        for x in h.columns:
            q = s[x]; m = q != 0
            if m.any(): i = (q != q.shift()).cumsum()[m]; T.append(pd.DataFrame({"g": g[x][m].groupby(i).sum(), "net": net[x][m].groupby(i).sum(), "size": h[x][m].abs().groupby(i).mean(), "bars": h[x][m].groupby(i).size(), "way": q[m].groupby(i).first()}))
        T = pd.concat(T); T = T[T["size"] > 1e-6]; e = (1 + d).cumprod(); yrs = len(d) / 365; big = T.g.abs() / T["size"]; big = big >= big.quantile(.8)
        o = {"days": len(d), "sharpe": sh(d), "t": round(float(d.mean() / d.std() * len(d) ** .5), 2) if d.std() > 0 else None, "sharpe before costs": sh(day(g)[d.index]), "a day, % of the account": round(100 * float(d.mean()), 4), "worst fall %": round(100 * float(1 - (e / e.cummax()).min()), 1),
             "trades a day": round(len(T) / len(d), 2), "right, of 100": round(100 * float((T.g > 0).mean()), 1), "right on the 20 % largest": round(100 * float((T.g > 0)[big].mean()), 1), "gain a trade before costs, bps of its size": round(1e4 * float(T.g.sum() / T["size"].sum()), 1), "after costs": round(1e4 * float(T.net.sum() / T["size"].sum()), 1),
             "average win / average loss, after costs": round(float((T.net / T["size"])[T.net > 0].mean() / -(T.net / T["size"])[T.net <= 0].mean()), 2) if (T.net > 0).any() and (T.net <= 0).any() else None, "won after costs, of 100": round(100 * float((T.net > 0).mean()), 1), "captured %": round(100 * float(g.sum().sum() / (h.abs() * r.abs()).sum().sum()), 1), "earned per dollar traded, bps (cost 9.5)": round(1e4 * float(g.sum().sum() / t.sum().sum()), 1), "money at work %": round(100 * float((h.abs().sum(axis=1) / n).mean()), 1), "sharpe by year": {int(y): sh(v) for y, v in d.groupby(d.index.year) if len(v) > 30}}
        d2 = d - day(c)[d.index]; o["at double cost, sharpe"] = sh(d2)
        dm = d + day(c)[d.index] * (1 - MAKER / COST); o["at the maker cost, ONLY IF FILLED"] = {"sharpe": sh(dm), "t": round(float(dm.mean() / dm.std() * len(dm) ** .5), 2) if dm.std() > 0 else None}
        if k == 0:
            w = T.way > 0; o["longs, shorts: after costs, bps"] = [round(1e4 * float(T.net[m].sum() / max(T["size"][m].sum(), 1e-9)), 1) for m in (w, ~w)]
            bot = pd.read_csv(HERE / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; z = pd.concat({"bot": bot, "x": d}, axis=1).dropna()
            if len(z) > 200: v = z.rolling(90, min_periods=60).std(); v["x"] = np.maximum(v.x, z.x.expanding(60).std()); u = (z / v.shift(1).replace(0, np.nan)).dropna(); o["beside the bot"] = {"correlation, 1 day": round(float(z.corr().iloc[0, 1]), 2), "correlation, 7 days": round(float(z.resample("7D").sum().corr().iloc[0, 1]), 2), "bot": sh(u.bot), "with a quarter of the risk in it": sh(.75 * u.bot + .25 * u.x), "days": len(u)}
            o["distance to 2 % a day"] = {"alone": distance(d)}
            if len(z) > 200: o["distance to 2 % a day"] |= {"the bot, same days": distance(u.bot / 100), "the bot with a quarter of the risk in it": distance((.75 * u.bot + .25 * u.x) / 100)}
        out["as decided" if k == 0 else f"{k} bar late"] = o
    if verbose: print(json.dumps(out, indent=1))
    # saved in judged/, not results/: git ignores every folder of that name
    if save: p = HERE / "judged"; p.mkdir(exist_ok=True); (p / f"{name}{'_final' if 'once' in px.get('read', '') else ''}.json").write_text(json.dumps(out, indent=1) + "\n")
    return out
if __name__ == "__main__":
    if sys.argv[1] == "bot":     # made once by the study: STUDY_CACHE=DIR python fast.py bot
        import replay_days as rd, traded as T
        a = T.priced(rd.load().assign(bar="x").set_index("bar", append=True))[:CHOOSE]; b = T.priced(T.parts()["joined"]); pd.concat([a, b]).rename("bot").to_csv(HERE / "bot_daily.csv.gz", float_format="%.8g"); print(len(a), len(b))
    if sys.argv[1] == "test":
        px = panel("1h"); C = px["close"]; assert C.index[-1] <= pd.Timestamp("2021-12-31 23:00"); r = C.pct_change(fill_method=None); up = np.sign(C.shift(-1) / C - 1)
        x = judge(up, px, "always right", save=False, verbose=False); assert x["as decided"]["captured %"] > 99.9 and x["as decided"]["right, of 100"] > 99, x; print("always right: captured", x["as decided"]["captured %"], "| one bar late", x["1 bar late"]["captured %"])
        k = pd.DataFrame({"BTC": 100.0, "ETH": 100.0}, index=pd.date_range("2020-01-01", periods=240, freq="h")); k.iloc[100:, 0] *= 1.01; q = k * 0; q.iloc[99, 0] = 1; q.iloc[50, 1] = 1; q.iloc[51, 1] = -1; F0 = cs.funding; cs.funding = lambda i, c: F0(i, c) * 0
        y = judge(q, panel_from(k, "1h"), "one trade", save=False, verbose=False, delays=(0,))["as decided"]; cs.funding = F0; w = y["longs, shorts: after costs, bps"]; assert abs(w[0] - (100 - 3 * 0 - 19 * 2) / 2) < .06 and abs(w[1] + 19) < .06, y; print("a +100 bps trade in and out counts 81, a flat one -19, a turn pays each side once: ok")
        k.iloc[120, 0] = np.nan; q = (k * 0 + 1).where(k.notna()); tl = [run(q, panel_from(k, "1h"), i)[6 - 1].BTC.sum() for i in (0, 1)]; assert abs(tl[0] - tl[1]) < 1e-9, tl; print("a missing bar costs nothing, on time or late: ok")
        one = judge(C.notna() * 1.0, px, "hold", save=False, verbose=False)["as decided"]; h, r2, g, c, f, t, n = run(C.notna() * 1.0, px); print("holding: trades", one["trades a day"], "captured", one["captured %"], "| BTC gross equals its own moves", bool(abs(g.BTC.sum() - (r2.BTC * (h.BTC > 0)).sum()) < 1e-9))
        judge(C.notna() * 1.0, px, "self_test", verbose=False); q = json.loads((HERE / "judged/self_test.json").read_text())["as decided"]; assert {"beside the bot", "distance to 2 % a day", "at the maker cost, ONLY IF FILLED"} <= set(q); (HERE / "judged/self_test.json").unlink(); print("a result is saved, with every line: ok")
        s = ((C / C.shift(1) - 1) / r.rolling(720, min_periods=600).std()).clip(-2, 2) / 2; judge((-s).rolling(4, min_periods=1).mean(), px, "last hour reverses, held 4 (finding 27: 10 bps a dollar traded, Sharpe 3.8 before costs, 0.2 after)", save=False)
