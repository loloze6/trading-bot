"""Dig 9, part 2: everything else we have that trades often, at the price of a trade; then Hyperliquid and Deribit coin by coin. FIXED positions, nothing re-chosen.
  CACHE=DIR VENV_PYTHON -W ignore price/rest.py    -> tables/rest.json      (first: price/fetch.py, minutes.py, effects.py)      Rules written before any figure here (2026-12-24); words, costs and measures are tonight.py's.
TABLE 1, more lines: `106 effects netted` (recent/together.py's `all`) and the same averaged over 24 hours (`all24`): Binance spot, equal money a coin, funding | `bot, hourly strategies` and, beside, `bot, daily and 4-hour`: the rows of
  bot_positions_from_2022 by bar, at the whole bot's size (9.47), 82 % of trades sent | `shared fall, L h`, L = 2, 4, 6, 12: B22's falls of over 2/3 of the coins, bought an hour later, held L hours (falls/scales, the events unchanged), the
  whole account in it, two trades an event; no funding counted; its error is over events, its days are the events' days.
TABLE 2: only coins with a price at the place; today's cost of that morning, coin by coin (venues/by_coin.csv, 250 USD, + the fee at market: Kraken 5, Hyperliquid 4.5, Deribit 3.5), the same in all years. Three columns: Kraken, Hyperliquid, Deribit, ON THE
  SAME COINS (those all three have; a coin left out has its position put to 0, the others unchanged). For the falls, the plain average of those coins' costs. What counts is the DIFFERENCE between places, paired by day.
FILLED ONE MINUTE LATE: learning (both) and the two books of effects, on Binance's perpetuals, every trade at the price of hh:00 against hh:01 (minutes.py). Kraken's mark by the minute is not on disk for these years: not done; for the bot the checker's cost_mark stands.
ROOM: the account at which the middle order is 1 % of the coin's average traded value of an hour on Kraken Futures that year (as cells/factors.py), learning and effects.
EXPECTED: effects netted 4 to 5 bps before costs since 2022 (5.8 to 2024): killed by cost, about 0 at 5 bps, nothing in 2025-26; `all24` more a dollar, less traded, alive at 5; bot's hourly strategies 10 to 20 bps, killed by cost; shared falls empty (known: B22); Hyperliquid adds
  about 3 bps a side to all, Deribit 1.5 to 2. One minute costs learning a few bps of its 15. Lines here: 8, all shown.
Why this can't leak: costs changed after the fact on finished positions; days to 2026-08-31; today's prices laid on 2022-26 are not a past result."""
import contextlib, io, json, sys
from pathlib import Path
import numpy as np, pandas as pd
with contextlib.redirect_stdout(io.StringIO()): import tonight as Z
from tonight import L, K, HERE, FAST, pct, line, out
D = Path(L.C); own = K.small * 1.0; V = pd.read_csv(FAST / "venues/by_coin.csv").pivot(index="coin", columns="place", values="250"); PL = {"Kraken Futures": 5, "Hyperliquid": 4.5, "Deribit": 3.5}; three = V[list(PL)].dropna().index; place = {p: V.loc[three, p] + f for p, f in PL.items()}; out.clear(); two = {}
def places(name, day, coins):
    c = [x for x in coins if x in three]; A = {p: day({x: float(place[p][x]) for x in c}, c) for p in PL}; k = A["Kraken Futures"]; T = float(k.t.sum())
    two[name] = {"coins": len(c), "left out": sorted(set(coins) - set(c)), **{p: {"cost paid on average, bps": round(1e4 * float((v.gross - v.net).sum()) / T, 1), "% a day, error": pct(v.net), "less Kraken, % a day, error": pct(v.net - k.net), "2025-26 % a day, error": pct(v.net["2025":]), "worst fall %": Z.fall(v.net)} for p, v in A.items()}}; print("  places", name, json.dumps(two[name]), flush=True)
# 1. effects
E = pd.read_pickle(D / "effects.pkl"); sys.path[:0] = [str(FAST / "cells")]; import build as b; px = b.r.binance("1h"); C = px["close"]
def effects(p, q=px):
    h, _, g, _, f, t, n = b.fast.run(p, q); cut = slice("2022", "2026"); w = lambda x: x.div(n, axis=0).fillna(0)[cut]; g, f, t, h = w(g - f), None, w(t), w(h)
    def day(k, only=None):
        x = own.T.reindex(t.index.year).set_axis(t.index).reindex(columns=t.columns) * 1e-4 if k is None else pd.Series(k).reindex(t.columns) * 1e-4 if isinstance(k, dict) else k * 1e-4; c = only or list(t); a = g[c].sum(axis=1); return pd.DataFrame({"net": a - (t * x)[c].sum(axis=1), "gross": a, "t": t[c].sum(axis=1)}).resample("D").sum()
    return day, h, t
# 2. rooms and minutes
val = {}
for c in C: d = pd.read_csv(b.fast.cs.LOCAL / f"joined/kraken_{c}USD_1h.csv", usecols=["timestamp", "close", "volume"]); d.index = pd.to_datetime(d.timestamp); d = d["2022-09":"2026-08-31"]; v = d.close * d.volume; val[c] = v.groupby(v.index.year).mean()
val = pd.DataFrame(val).T
def room(t): o = {}; t = t.where(t > 1e-9); [o.__setitem__(y, round(float(np.nanmedian(val[y].reindex((m := t.loc[str(y)].stack()).index.get_level_values(1)).to_numpy() * .01 / m.to_numpy())), -2)) for y in range(2023, 2027)]; return o
MN = pd.read_pickle(D / "minute.pkl"); MR = {m: L.ret(MN[m].shift(-1).reindex(L.P.index)) for m in (0, 1)}      # row t earns from t's close to the next: price at hh+1:00 or hh+1:01 against the hour before
def weights(p): p = pd.DataFrame(p, L.P.index, L.cols).where(L.P.notna(), 0); w = p.div(np.maximum(p.abs().sum(axis=1), 5), axis=0).shift(1).reindex(L.IX).fillna(0); return w.diff().abs().fillna(w.abs())
for n, p in (("learning, in the state", Z.p), ("learning, all", L.LV)):
    day = lambda k, only=None, p=p: L.account(np.where(np.isin(L.cols, only), p, 0) if only else p, 0, L.RB, L.COST if k is None else np.tile(pd.Series(k).reindex(L.cols).fillna(0).to_numpy() * 1e-4, (len(L.IX), 1)))
    def full(k, only, p=p): x = day(k, only); x["gross"] = day({c: 0 for c in L.cols}, only).net; return x
    places(n, full, L.cols); z = {m: L.account(p, 0, MR[m], np.zeros_like(L.COST)) for m in (0, 1)}; out[n + ", more"] = {"before trading costs, bps a dollar: at hh:00, one minute later": [round(1e4 * float(v.net.sum() / v.t.sum()), 1) for v in z.values()], "less by a minute, % a day, error": pct(z[1].net - z[0].net), "room, USD": room(weights(p))}; print(n, json.dumps(out[n + ", more"]))
for n, k in (("106 effects netted", "all"), ("106 effects netted, averaged over 24 h", "all24")):
    day, h, t = effects(E[k]); w = E[k].reindex(C.index).fillna(0); z = []
    for m in (0, 1): R = L.ret(MN[m].shift(-1).reindex(L.P.index)); z.append(pd.DataFrame(h.reindex(L.IX)[L.cols].to_numpy() * R, L.IX, L.cols).sum(axis=1).resample("D").sum())
    T = float(t.sum().sum()); line(n, day, {"on perpetuals, no funding, bps a dollar: at hh:00, one minute later": [round(1e4 * float(x.sum()) / T, 1) for x in z], "less by a minute, % a day, error": pct(z[1] - z[0]), "room, USD": room(t)}); places(n, day, list(t))
# 3. the bot by the bar of its strategies
X = K.x; size = K.T.line(K.book(K.own(K.small)))["size"]; ncoin = X.groupby("day").coin.nunique()
def bot(sel):
    x = X[sel]; f = pd.Series(K.f, X.index)[sel]; g = x.gross - x.held * f; t = x.traded * K.T.SENT; o = K.own(K.small); o = pd.Series(o, X.index)[sel]; al = lambda v: (v.groupby(x.day).sum() / ncoin).fillna(0) * size
    def day(k, only=None): ok = x.coin.isin(only) if only else pd.Series(True, x.index); c = o if k is None else x.coin.map(k) if isinstance(k, dict) else k; return pd.DataFrame({"net": al((g - t * c * 1e-4).where(ok, 0)), "gross": al(g.where(ok, 0)), "t": al(t.where(ok, 0))})
    return day
for n, s in (("bot, hourly strategies", X.bar == "1h"), ("bot, daily and 4-hour", X.bar != "1h"), ("the whole bot", X.bar != "")): d = bot(s); line(n, d); places(n, d, sorted(X.coin.unique()))
assert abs(out["the whole bot"]["% a day, error, by cost"]["Kraken's own"][0] - .115) < .002
# 4. the shared falls
sys.path[:0] = [str(FAST / "falls/scales")]; import scales as sc; F, M, P, need = sc.world("25"); ix = M.index; _, cst = sc.costs(); mean3 = {p: float(place[p].reindex([c for c in C if c in three]).mean()) for p in PL}; q = {}
for H in (2, 4, 6, 12):
    k = sc.events(sc.share(F, M, H, need), 2 / 3, 9, max(6, 2 * H), H + 1); k = k[(ix[k] >= "2022-01-01") & (k + H + 1 < len(ix))]; v = P[k + H + 1] / P[k + 1] - 1; y = ix[k].year; e = float(v.std(ddof=1) / len(v) ** .5); N = len(pd.date_range("2022-01-01", "2026-08-31")); c0 = np.array([cst[i] for i in y]) / 2
    f = lambda c: [round(100 * float((v - 2 * c).sum()) / N, 3), round(100 * e * len(v) / N, 3)]; m = float(v.mean()); mo = float((v - 2 * c0).mean())
    out[f"shared fall, {H} h"] = {"events": len(v), "before trading costs, bps a dollar, error": [round(5e3 * m, 1), round(5e3 * e, 1)], "accounts traded a day": round(2 * len(v) / N, 2), "% a day, error, by cost": {"Kraken's own": f(c0)} | {str(c): f(c * 1e-4) for c in Z.BPS}, "before costs by year, bps a dollar": {int(i): round(5e3 * float(v[y == i].mean()), 1) for i in sorted(set(y))}, "at the three places' average cost, % a day": {p: f(c * 1e-4) for p, c in mean3.items()}, "word": "ALIVE" if mo > 2 * e else "KILLED BY COST" if m > 2 * e else "EMPTY"}; print(H, json.dumps(out[f"shared fall, {H} h"]))
(HERE / "tables/rest.json").write_text(json.dumps({"table 1": out, "table 2, 250 USD orders, prices of one morning laid on every year": two, "average cost of the coins the three have": mean3}, indent=1) + "\n")
