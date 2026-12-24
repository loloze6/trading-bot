"""Rules already counted, read again on lists of coins one could have picked: no new variant, no number changed.
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/listed.py spot | futures | judge
Written before the results (2026-12-24). BRIEFS rule 17, and the study session's two requests.
 spot     all_panic and excited (crowd.py), days to 2021, on the 25 coins most traded at the time on Binance spot, dead ones in (the list of then.py), hourly closes and dollars.
 futures  the four rules of forced.py, days to 2024-12-31, on the 25 most traded AT THE TIME among every perpetual Kraken Futures listed at each date, the ones since removed included (its charts still
          serve them): each day the 25 with the most dollars over the 30 days before, listed 90 days; without the 4 final coins (never fetched), dollars, currencies, metals, stocks, wrapped tokens.
          On the MARK price. A removed contract stays at its last mark price (kinder than life); it is no member when that price has not moved for 24 h.
The average coin, the ranks and new positions are the members' only; a coin that leaves the list keeps its position to the end of its 24 h; money is shared over the members.
A rule STANDS if Sharpe is at least 0.5 after 9.5 bps and funding, and above 0 one hour late. Expected: excited and all_panic lose a third to a half of their Sharpe; forced ones stay under the bar.
Whatever comes out, the bar for a candidate stays t 2.9 to 3.3 (30 variants done): standing here only says the figure on our 25 was not made by the choice of the coins.
Why this can't leak: lists use the days before; closed hours only; a position earns from the next hour; rows after 2024-12-31 are never stored."""
import json, os, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import crowd as K, then as N, forced as Fo, minutes as M, cross_section_wide as wide; fast = K.fast; CACHE = Path(os.environ["STUDY_CACHE"]); END = Fo.END
NOT = {"EUR", "GBP", "AUD", "CHF", "CAD", "JPY", "XAU", "XAG", "PAXG", "XAUT", "USDT", "USDC", "DAI", "FDUSD", "TUSD", "USDE", "PYUSD", "WBTC", "STETH", "WETH"}
def get(u):
    for i in range(7):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read())
        except urllib.error.HTTPError as e:
            if e.code in (400, 404): return {}
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    raise err
def candles(a):
    c, kind, res = a; step = {"1h": 3600, "1d": 86400}[res]; t, end, out = int(pd.Timestamp("2022-03-01").timestamp()), int(END.timestamp()), {}
    while t <= end:
        p = get(f"https://futures.kraken.com/api/charts/v1/{kind}/PF_{'XBT' if c == 'BTC' else c}USD/{res}?from={t}&to={end}"); g = p.get("candles") or []
        if not g and not out:                            # its servers disagree on dead contracts: an empty answer is asked again
            for _ in range(3): g = (p := get(f"https://futures.kraken.com/api/charts/v1/{kind}/PF_{'XBT' if c == 'BTC' else c}USD/{res}?from={t}&to={end}")).get("candles") or []
        for x in g:
            if x["time"] // 1000 <= end: out[x["time"] // 1000] = float(x["close"]) if kind == "mark" else float(x.get("volume") or 0)
        if not g or not p.get("more_candles") or g[-1]["time"] // 1000 + step <= t: break
        t = g[-1]["time"] // 1000 + step
    s = pd.Series(out, dtype=float).sort_index(); s.index = pd.to_datetime(s.index, unit="s"); return kind, c, s
def frame(G): return pd.DataFrame({c: s for _, c, s in G if len(s)}).sort_index()
def top(value, n=25): v = value.asfreq("D"); old = v.notna().cumsum() > 90; return v.rolling(30, min_periods=20).mean().shift(1).where(old).rank(axis=1, ascending=False) <= n
def mask(T, C): return T.reindex(columns=C.columns).reindex(C.index.normalize(), fill_value=False).set_axis(C.index).fillna(False).astype(bool) & C.ffill(limit=24).notna()
def spot_rule(n, C, V, Mb):
    C = C.ffill(limit=24); lr = np.log(C).diff(); s = lr.rolling(720, min_periods=480).std()
    if n == "excited": return K.hold(((np.log(C / C.shift(4)) / (s * 2)).abs().ge(3) & (V.rolling(4).mean() / K.usual(V) >= 3) & Mb) * 1.0, 24)
    m = lr.where(Mb).mean(axis=1); e = (m.rolling(4).sum() / (m.rolling(720, min_periods=480).std() * 2) <= -3) * 1.0; return K.hold(pd.DataFrame({c: e for c in C}).where(Mb, 0), 24)
def forced_rule(n, C, D, Mb):
    px = {"close": C}; _, lr, s, g, L = Fo.parts(px, D)
    if n != "forced_market": return K.hold(Fo.signal(n + "_now", px, D).where(Mb, 0), 24)
    T = L.where(Mb).sum(axis=1, min_count=1); m = lr.where(Mb).mean(axis=1); e = (Fo.big(T) & (m.abs() >= m.rolling(720, min_periods=480).std().shift(1))) * -np.sign(m.fillna(0)); return K.hold(pd.DataFrame({c: e for c in C}).where(Mb, 0), 24)
def show(nm, p, C, Mb, a=None):
    n = Mb.sum(axis=1).replace(0, np.nan); o = {}; ours = [c for c in C if c in fast.COINS]; oth = [c for c in C if c not in fast.COINS]
    for k, late, cost in (("as decided", 0, 9.5e-4), ("1 hour late", 1, 9.5e-4), ("at 15 bps", 0, 15e-4)):
        h, r, g, c, f, t, _ = fast.run(p, {"close": C, "bar": "1h", "from": a}, late, cost); d = (g - c - f).sum(axis=1).div(n.reindex(g.index)).fillna(0).resample("D").sum(); d = d[(h.abs().sum(axis=1).resample("D").sum() > 0).idxmax():]; o[k] = {"sharpe": fast.sh(d), "t": round(float(d.mean() / d.std() * len(d) ** .5), 2)}
        if k == "as decided": o["by year"] = {int(y): fast.sh(v) for y, v in d.groupby(d.index.year) if len(v) > 30}; q = lambda x: round(1e4 * float((g - c - f)[x].sum().sum() / max(t[x].sum().sum(), 1e-9)), 1); o["net per dollar traded, bps: ours, others"] = [q(ours), q(oth)]; o["traded on ours, of 100"] = round(100 * float(t[ours].sum().sum() / t.sum().sum()))
    o["STANDS"] = o["as decided"]["sharpe"] >= .5 and o["1 hour late"]["sharpe"] > 0; print(nm, o, flush=True); return o
if __name__ == "__main__":
    w = sys.argv[1]
    if w == "spot":
        A = N.daily_members(); ever = [c for c in A if A[c].any()]; N.table([c + "USDT" for c in ever], "1h", {4: "close", 7: "value"}).to_pickle(CACHE / "then_hours.pkl"); print(len(ever), "coins")
    if w == "futures":
        a = {x for k in ("mark", "trade", "spot") * 5 for x in get(f"https://futures.kraken.com/api/charts/v1/{k}")}; C = {x[3:-3].replace("XBT", "BTC") for x in a if x.startswith("PF_") and x.endswith("USD")}; k0 = len(C)     # the list changes from one of its servers to the next: all of 15 calls
        C |= {p.split("/")[-2][:-4] for p in N.B.ls("data/spot/monthly/klines/", "/") if p.split("/")[-2].endswith("USDT") and p.isascii()}      # and every name Binance ever listed: LUNA's candles are served though no list names it
        C = sorted(c for c in C if c not in NOT | N.FINAL and wide.ok(c + "USDT") and not (c.endswith("X") and len(c) > 4 and c not in ("DYDX",))); print(k0, "names in Kraken's lists;", len(C), "names asked")
        with ThreadPoolExecutor(10) as ex:
            Dm, Dv = frame(ex.map(candles, [(c, "mark", "1d") for c in C])), frame(ex.map(candles, [(c, "trade", "1d") for c in C])); T = top((Dm * Dv).where(Dm.notna())); ever = [c for c in T if T[c].any()]; T.to_pickle(CACHE / "listed_top.pkl"); last = Dm.apply(lambda x: x.last_valid_index()); print("ended before 2024-12-31:", int((last < END.normalize()).sum()), "| last dollars traded over 30 days before the end, none:", int(((Dm * Dv)[-30:].sum() == 0).sum()), "| LUNA days", int(Dm["LUNA"].notna().sum()) if "LUNA" in Dm else None); print(Dm.shape[1], "had a candle to 2024;", len(ever), "were ever in the 25:", " ".join(ever), flush=True); assert not N.FINAL & set(Dm)
            H = frame(ex.map(candles, [(c, "mark", "1h") for c in ever])); H.to_pickle(CACHE / "listed_mark.pkl"); G = list(ex.map(Fo.series, [(c, k) for c in ever for k in ("liquidation-volume", "open-interest")])); pd.concat({(k, c): s for k, c, s in G if len(s)}, axis=1).sort_index().to_pickle(CACHE / "listed_forced.pkl"); print(H.shape, H.index[-1], "coins with closures", sum(1 for k, c, s in G if k.startswith("liq") and len(s)))
    if w == "judge":
        out = {}; X = K.extra(); c = X["close"].reindex(columns=fast.COINS).dropna(axis=1, how="all").asfreq("h"); V = X["value"].reindex(index=c.index, columns=c.columns); on = c.ffill(limit=24).notna()
        for n in ("all_panic", "excited"): assert np.allclose(spot_rule(n, c, V, on), K.signal(n, {"close": c}, {"value": V}), atol=1e-9), n
        q = pd.read_pickle(CACHE / "then_hours.pkl").asfreq("h"); C, V = q["close"], q["value"]; Mb = mask(N.daily_members(), C)
        for n in ("all_panic", "excited"): out[n] = show(n, spot_rule(n, C, V, Mb), C, Mb)
        C = pd.read_pickle(CACHE / "listed_mark.pkl").asfreq("h"); D = pd.read_pickle(CACHE / "listed_forced.pkl"); Mb = mask(pd.read_pickle(CACHE / "listed_top.pkl"), C) & (C.diff().abs().rolling(24, min_periods=1).sum() > 0); c = Fo.mark().asfreq("h"); d = Fo.data()
        for n in Fo.NAMES: assert np.allclose(forced_rule(n, c, d, c.ffill(limit=24).notna() & (d["liquidation-volume"].reindex(index=c.index, columns=c.columns).notna() if n == "forced_market" else True)), Fo.signal(n, {"close": c}, d), atol=1e-9), n
        print("the same positions as before on our coins; members a day on Kraken Futures", {int(y): round(float(v.mean()), 1) for y, v in Mb.sum(axis=1).groupby(Mb.index.year)})
        for n in Fo.NAMES: out[n] = show(n, forced_rule(n, C, D, Mb), C, Mb)
        (K.HERE / "listed.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
