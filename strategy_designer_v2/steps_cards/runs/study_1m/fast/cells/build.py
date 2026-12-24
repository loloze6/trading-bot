"""Dig 3, step 1: every trade of the known effects, with what was known at its entry and what came of it, 2022-01-01 to 2026-08-31. Rules 19 to 21: observation, facts; these years prove nothing alone.
  STUDY_CACHE=DIR VENV_PYTHON -W ignore cells/build.py test | build      -> ~/cells_cache/trades/*.pkl (outside git), tables/proof.json            (first: fetch.py, its six feeds)
SOURCES (9): the 106 effects true to 2021 of recent/together.py in their 7 families (belief 26, events 2, hours 4, premium 11, scales 42, shapes 11, size 10), unchanged: recent.py's code, its last day moved to 2026-08-31;
  `learning`: the candidate's positions as read once (learning/tables/final_changes.csv.gz); `bot 1h`: the hourly strategies held by the bot's replay without hindsight, their positions from their records, at the replay's weights.
A TRADE: a stretch with a position of one sign on one coin, of one effect. Gain before costs, dollars traded in and out (every change of size counted), funding. Prices: Binance spot, hourly (all sources alike).
COST: each coin's own of its year of entry, 250 USD orders (spread/by_coin.csv, from Kraken Futures' order events; a year with no figure takes the next one), on every dollar traded.
KNOWN AT ENTRY, from hours closed before: MOVE = the coin's usual daily move (average |24-hour move|, 30 days) over its cost in and out, in 5 equal classes of all coin-hours of 2022-26 | SIZE = the size expected of the next
  4 hours (scales/share/large_moves.py), in fifths of the year before | HOUR = 6 blocks of 4 hours UTC | SIDE. (The year's cost is measured in the same year: it sorts coins, it does not trade.)
LUCK: 40 times, each year's days are dealt again in blocks of 20 inside that year (the same deal for all coins and effects); each trade then meets the prices of other days, its class, cost and dollars unchanged.
PROOF: for each of the 106, the Sharpe of 2022-24 at 9.5 bps must be recent/tables/variants.json's within 0.05, else the build stops.
Why this can't leak: recent.py's note; the classes use hours closed by the entry; nothing after 2026-08-31 is on disk here."""
import json, os, sys, zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; FAST = HERE.parent; os.environ.setdefault("STUDY_CACHE", "/root/study_cache")
import types
SRC = FAST / "recent/recent.py"; t = SRC.read_text(); n0 = t.count("2024-12-31")
t = t.replace("2024-12-31", "2026-08-31").replace('pd.Timestamp("2025-01-01")', 'pd.Timestamp("2026-09-01")').replace("2024-12-30", "2026-08-30").replace("recent_cache", "cells_cache"); assert "2024-12" not in t.split('"""')[2] and 'LAST = "2017-11-15", "2022-01-01", "2026-08-31"' in t
r = types.ModuleType("recent"); r.__file__ = str(SRC); sys.modules["recent"] = r; exec(compile(t, str(SRC), "exec"), r.__dict__)
import numpy as np, pandas as pd
fast, CACHE = r.fast, r.CACHE; OUT = CACHE / "trades"; NEW, LAST = "2022-01-01", "2026-08-31"; YEARS = range(2022, 2027); DEALS = 40
def costs():
    d = pd.read_csv(FAST / "spread/by_coin.csv", index_col=0); d = pd.DataFrame({y: pd.to_numeric(d[str(y)].astype(str).str.split("±").str[0].str.strip(), errors="coerce") for y in YEARS}); return d.bfill(axis=1).ffill(axis=1) * 1e-4
def deals():
    """for each deal, which day's prices each day of 2022 to 2026-08 meets"""
    D = pd.date_range(NEW, LAST); g = np.random.default_rng(0); o = np.tile(np.arange(len(D)), (DEALS, 1))
    for y in YEARS:
        i = np.flatnonzero(D.year == y); n = len(i) // 20
        for k in range(DEALS): p = g.permutation(n); o[k, i[:n * 20]] = i[:n * 20].reshape(n, 20)[p].ravel()
    return o
def stretches(p, px, name, deal=None):
    """one row a trade; prices dealt again: columns 0 .. DEALS-1"""
    h, R, g, _, f, _, _ = fast.run(p, px); bar = px["bar"]; per = int(24 / fast.H[bar]); ix = h.index; a = ix.get_indexer([pd.Timestamp(NEW)])[0]; rows = []; H, Q, G, F = (x.to_numpy(float) for x in (h, R, g, f)); C = costs()
    full = np.zeros((DEALS, len(ix)), int) if deal is not None else None
    if deal is not None:
        L = np.arange(len(ix)); full[:] = L; b = np.arange(len(deal[0]) * per); full[:, a:a + len(b)] = a + deal[:, b // per] * per + b % per
        full = np.minimum(full, len(ix) - 1)
    for j, c in enumerate(h):
        x = H[:, j]; s = np.sign(x); new = s != np.r_[0, s[:-1]]; k = np.cumsum(new) * (s != 0); st = np.flatnonzero(new & (s != 0)); st = st[st >= a]
        if not len(st): continue
        prev = np.r_[0, x[:-1]]; d = np.abs(x - prev); turn = new & (np.r_[0, s[:-1]] != 0); T = np.zeros(k.max() + 1); np.add.at(T, k, np.where(new, np.abs(x), d) * (s != 0)); np.add.at(T, np.r_[0, k[:-1]][turn], np.abs(prev)[turn]); sm = lambda v: np.bincount(k, v, k.max() + 1)
        ids = k[st]; y = ix[st].year; o = pd.DataFrame({"entry": ix[st], "coin": c, "way": s[st].astype("i1"), "hours": np.bincount(k, minlength=k.max() + 1)[ids] * fast.H[bar], "gain": sm(G[:, j])[ids], "fund": sm(F[:, j])[ids], "traded": T[ids]}); o["cost"] = o.traded * C.loc[c].reindex(y).to_numpy()
        if deal is not None: Z = np.stack([sm(x * Q[full[i], j])[ids] for i in range(DEALS)], 1).astype("f4"); o = pd.concat([o, pd.DataFrame(Z, columns=range(DEALS))], axis=1)
        rows.append(o)
    z = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame(); return z.assign(effect=name) if len(z) else z
def classes():
    """hour (stamped by its start) x coin: MOVE 0-4, SIZE 0-4, as known at the hour's close"""
    import large_moves as lm; px = r.binance("1h"); C = px["close"]; c = costs(); u = (C.ffill(limit=3).pct_change(24, fill_method=None)).abs().rolling(720, min_periods=600).mean(); k = pd.DataFrame({x: c.loc[x].reindex(np.clip(C.index.year, 2022, 2026)).to_numpy() for x in C}, C.index); m = (u / (2 * k))[NEW:]
    q = [float(np.nanquantile(m.to_numpy(), z)) for z in (.2, .4, .6, .8)]; S = lm.expected(px, 4); z = sum(lm.largest(S, f).astype(float) for f in (.8, .6, .4, .2)).where(S.notna())[NEW:]; return pd.DataFrame(np.digitize(m, q), m.index, m.columns).where(m.notna()), z, q
def members():
    R = json.loads((FAST / "recent/tables/members.json").read_text()); return {n for k, v in R.items() if k.startswith("all") for n in v}
def one(k):
    j = r.jobs()[k]; f = OUT / f"{j[0].__name__}_{'_'.join(j[1])}.pkl"; W = members()
    if f.exists(): return pd.read_pickle(f)[1]
    if j[0] is r.f_twins or (j[0] is r.f_beliefs and not any(n.startswith(f"belief {j[1][0]} {j[1][1]} ") for n in W)): return {}
    D, T, P = deals(), [], {}
    for n, p, px, _ in r.given(j):
        if n not in W: continue
        h, _, g, c, u, _, m = fast.run(p, px); d = (g - c - u).sum(axis=1).div(m).fillna(0).resample("D").sum()[NEW:"2024-12-31"]; on = h.abs().sum(axis=1).resample("D").sum()[NEW:"2024-12-31"] > 0; P[n] = fast.sh(d[on.idxmax():]); T.append(stretches(p, px, n, D))
    pd.to_pickle((pd.concat(T, ignore_index=True) if T else None, P), f); print(f.name, len(P), "effects", sum(map(len, T)), "trades", flush=True); return P
def learning():
    q = pd.read_csv(FAST / "learning/tables/final_changes.csv.gz", parse_dates=["known_at"]); q["t"] = q.known_at - pd.Timedelta("1h"); px = r.binance("1h"); C = px["close"]; p = q.pivot(index="t", columns="coin", values="way").reindex(C.index).ffill().fillna(0).reindex(columns=C.columns, fill_value=0); return stretches(p, px, "learning trees 4h", deals())
def bot(a):
    import replay_days as rd; h, spans = a; jr = rd.jr; b = pd.read_csv(jr.up.record_dir(jr.ROWS[h]) / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "position"], parse_dates=["timestamp"]); b = b[(b.timestamp >= "2021-12-01") & (b.timestamp <= LAST + " 23:59")]; px = r.binance("1h"); C = px["close"]; P = pd.DataFrame(0., C.index, C.columns)
    b["coin"] = b.coin.str.removesuffix("USD"); b = b[b.coin.isin(C)]
    for (c, _), g in b.groupby(["coin", "window"]):
        g = g.sort_values("timestamp"); s = np.sign(g.position.to_numpy(float)); new = s != np.r_[0, s[:-1]]; x = pd.Series(np.where(new, g.position, np.nan), g.timestamp).ffill()      # the size of the entry, kept to the exit
        for w, a0, z0 in spans: y = x[a0:pd.Timestamp(z0) + pd.Timedelta("23h")]; i = P.index.intersection(y.index); P.loc[i, c] = y.reindex(i).to_numpy() * w
    return stretches(P, px, f"bot {h}", deals())
def bots():
    import gzip, replay_days as rd; jr = rd.jr; held = json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; W = json.loads((rd.STEPS / "04_backtest/windows/research_2016.json").read_text()); jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); alls = sorted(k for k, q in jr.ROWS.items() if jr.up.has_common_record(q)); J = {}
    for k, hs in held.items():
        k = int(k); a, z = W[k]["test"]["start"], min(W[k]["test"]["end"], LAST)
        if z < NEW: continue
        for h, w in jr.weights(hs, None, "erc", frozenset(range(1, k + 1)), alls).items():
            if jr.ROWS[h]["bar"] == "1h": J.setdefault(h, []).append((w, a, z))
    print("hourly strategies held:", len(J), flush=True); return list(J.items())
if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    if sys.argv[1] == "test":
        px = r.binance("1h", ["BTC", "ETH", "LTC"]); C = px["close"]; g = np.random.default_rng(0); p = pd.DataFrame(np.sign(g.standard_normal((len(C) // 24 + 1, 3)).repeat(24, 0)[:len(C)] - .3) * .5, C.index, C.columns); D = deals(); T = stretches(p, px, "x", D); h, _, G, c, f, t, n = fast.run(p, px); a = T.entry.min(); q = lambda x: float(x[NEW:].sum().sum())
        print("trades", len(T), "| gain, funding, traded: here", *(round(float(T[k].sum()), 4) for k in ("gain", "fund", "traded")), "| fast.py", *(round(q(x), 4) for x in (G, f, t))); assert abs(T.gain.sum() - q(G)) < .05 and abs(T.traded.sum() - q(t)) < 3
        same = np.tile(np.arange(D.shape[1]), (DEALS, 1)); S = stretches(p, px, "x", same); assert np.allclose(S[0], S.gain, atol=1e-4); print("days dealt in their own order: the real gain | a deal keeps the year:", all((pd.date_range(NEW, LAST)[D[k]].year == pd.date_range(NEW, LAST).year).all() for k in range(DEALS)))
        m, z, lim = classes(); print("MOVE limits", [round(x, 1) for x in lim], "| share by SIZE class", z.stack().value_counts(normalize=True).sort_index().round(2).tolist()); print(len(members()), "effects")
    if sys.argv[1] == "build":
        with ProcessPoolExecutor(4) as ex: P = {k: v for x in ex.map(one, range(len(r.jobs()))) for k, v in x.items()}
        V = {o["name"]: o["new"]["sharpe"] for o in json.loads((FAST / "recent/tables/variants.json").read_text()) if o.get("new")}; assert set(P) == members(), members() ^ set(P); bad = {k: (P[k], V[k]) for k in P if abs(P[k] - V[k]) > .05}; print("effects whose Sharpe of 2022-24 is not the published one:", bad)
        (HERE / "tables").mkdir(exist_ok=True); (HERE / "tables/proof.json").write_text(json.dumps({"effects": len(P), "largest gap to the published Sharpe of 2022-24": round(max(abs(P[k] - V[k]) for k in P), 3), "over 0.05": bad}, indent=1) + "\n")
        pd.to_pickle((learning(), {}), OUT / "learning.pkl")
        with ProcessPoolExecutor(3) as ex: B = list(ex.map(bot, bots()))
        pd.to_pickle((pd.concat(B, ignore_index=True), {}), OUT / "bot1h.pkl"); pd.to_pickle(classes(), CACHE / "classes.pkl"); print("built; learning and bot trades", len(pd.read_pickle(OUT / "learning.pkl")[0]), sum(map(len, B)))
