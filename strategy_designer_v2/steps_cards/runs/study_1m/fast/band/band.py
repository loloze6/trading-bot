"""Dig 17: could v28 trade less for the same gain? How much of what it trades is small adjustments, how much is undone within hours, and what do these bring?   VENV_PYTHON -W ignore band/band.py    -> tables/band.json
Written before any figure (2026-12-25, committed 05:24 Paris). Observation; no variant is judged: no gain of a bot with a band is computed here, only the dollars it would spare.
Known: `../buffer.py` (finding 6), daily closes only: a band of 10, 25, 50 % spares 0.3, 1.6, 5 % of the dollars. The checker: v28's 8 hourly strategies are 28 % of its weight, more than half of its trading. These 20 months gave the question: they prove no answer.
DATA: checker/two_positions.csv.gz (42 strategies, 24 coins, 2025-01 to 2026-08), hourly closes of the joined prices the bot decides on. A strategy's position drifts with the price between two rows.
THE BOT, as trading-bot/live/portfolio.py: target of a coin = sum of size x coin scalar x correlation factor x weight x account / 24 x the strategy's own position; money set again at 00:00 UTC, at most 3 x the account; each hour ONE order a coin = target less what is held.
  Out of the count: the first 24 hours of each 4-month window and its closing hour (the engine restarts from nothing). Orders under a millionth of the account are none.
USUAL SIZE of a coin: the average absolute position over the hours it holds one. Beside it, finding 6's: the average over all hours.
COUNTS, v28 and v8, dollars:
  1 SMALL: share of the dollars in orders under 10, 20, 30 % of the usual size; how much of it closes or opens a position, how much adjusts one; which bars make them (each order shared among 1d, 4h, 1h and the midnight setting of money, by the size of their parts).
  2 UNDONE: the part of an order taken back by the coin's later orders within 1, 4, 24 hours (the farthest the position returns towards where it was); by bar, and for small and large orders.
  3 WHAT THEY BRING: the coin's move over the next 4 and 24 hours on the order's side, bps a dollar traded, before cost and after the coin's own cost of that year (one side); small beside large, undone within 4 hours beside not. (Undone is known only afterwards: a description.) Error: weeks redrawn whole. Funding left out.
  4 WHAT A BAND WOULD SPARE, dollars only: no order until the target is off by more than 10, 20, 30 % of the usual size SO FAR, then to the target; a target of 0 or on the other side is always followed.
     THE QUESTION GOES ON (three variants, asked of the study session first) ONLY IF one of the three spares more than 10 % of v28's dollars.
CHECK FIRST: dollars traded a day against the checker's own count (two_live_own.json, "true").
  CORRECTED after the first run (the check only, no count changed): the checker divides 20 months of trades by its 1,704 days from 2022, and nets the strategies' trades at their plain weight; `plain` does the same. My first line divided by the days counted and never set the money again: 36.8 beside 14.2.
EXPECTED: v28: under 10 % of the usual size 5 to 15 % of the dollars, under 30 % about 40; undone within 24 h about 40 %, mostly hourly bars; small orders bring no less than large ones, within the errors; a band of 10 % spares under 3 %, of 30 % about 10: near the line. v8: less of everything.
Why this can't leak: positions and prices to 2026-08-31; the band's usual size is the past's; the moves after an order are read as outcomes only."""
import hashlib, json, sys; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; F = HERE.parent; ROOT = HERE.parents[5]; DATA = ROOT / "trading-bot/local_data/joined"; assert DATA.exists(), DATA
S = pd.read_csv(F / "checker/two_positions_strategies.csv", index_col=0); X = pd.read_csv(F / "checker/two_positions.csv.gz", parse_dates=["t"]); CO = sorted(X.coin.unique()); assert len(CO) == 24 and not {"ICP", "CVX", "QNT", "MANA"} & set(CO)
ix = pd.date_range("2025-01-01", "2026-09-01", freq="h")      # hour = the END of a bar
def px(c): d = pd.read_csv(DATA / f"kraken_{c}USD_1h.csv", usecols=["timestamp", "close"]); s = pd.Series(d.close.to_numpy(), pd.to_datetime(d.timestamp) + pd.Timedelta("1h")); return s[~s.index.duplicated()].reindex(ix)
P = pd.DataFrame({c: px(c) for c in CO}); HO = int(P.isna().sum().sum()); P = P.ffill().bfill(); r = P.pct_change().fillna(0).to_numpy(); PX = P.to_numpy(); n = len(ix); SI = list(S.index); BAR = S.bar.to_numpy()
ROW = np.full((n, len(SI), 24), np.nan); ROW[ix.get_indexer(X.t), pd.Index(SI).get_indexer(X.strategy), pd.Index(CO).get_indexer(X.coin)] = X.position
cuts = [pd.Timestamp(x) for x in ("2025-01-01", "2025-05-01", "2025-09-01", "2026-01-01", "2026-05-01", "2026-09-01")]; cut = np.isin(ix, cuts); out = np.zeros(n, bool); win = np.zeros(n, int)
for k, c in enumerate(cuts): out |= (ix >= c) & (ix <= c + pd.Timedelta("24h")); win[ix >= c] = k
CB = pd.read_csv(F / "spread/by_coin.csv", index_col=0); C5 = json.loads((F / "checker/two_costs.json").read_text()); cost = lambda c, y: float(str(CB.loc[c, str(y)]).split()[0]) if c in CB.index else C5[f"{c} {y}"]["mean"]
K = np.array([[cost(c, y) for c in CO] for y in ix.year]); assert np.isfinite(K).all()
G = ["1d", "4h", "1h", "money set at midnight"]
def bot(v, midnight=True):
    p = json.loads((ROOT / f"trading-bot/portfolios/{v}_24coins/portfolio.json").read_text()); w = {hashlib.md5(s["research"]["key"].encode()).hexdigest()[:12]: s["weight"] for s in p["strategies"]}; assert set(w) <= set(SI); W = np.array([w.get(s, 0.) for s in SI]); cs = p["coin_scaling"]; m = p["size"] * cs["correlation_factor"] * np.array([cs["coin_scalar"][c + "USD"] for c in CO]); U = W[:, None] * m[None] / 24
    q = np.zeros((len(SI), 24)); g = np.ones_like(q); a = 1.; N = np.zeros(24); A = 1.; T = np.zeros((n, 24)); O = np.zeros((n, 24)); D = np.zeros((n, 4, 24)); AC = np.ones(n); capped = 0; ra = np.zeros(n)
    for i in range(n):
        R = float((N * r[i]).sum()); pre = N * (1 + r[i]) / (1 + R); A *= 1 + R; a *= 1 + R; ra[i] = R; e = q * r[i]; g *= 1 + e; dr = q * (1 + r[i]) / (1 + e); q = np.where(np.isnan(ROW[i]), dr, ROW[i])
        if cut[i]: q = np.zeros_like(q)
        z = U * (q - dr) * g / a; new = (U * q * g / a)
        for k, b in enumerate(G[:3]): D[i, k] = z[BAR == b].sum(0)
        if ix[i].hour == 0 and midnight: old = new.sum(0); g[:] = 1; a = 1.; new = U * q; D[i, 3] = new.sum(0) - old
        N = new.sum(0); L = np.abs(N).sum()
        if L > 3: N = N * 3 / L; capped += 1
        T[i] = N; O[i] = N - pre; AC[i] = A
    O[np.abs(O) < 1e-6] = 0; return T, O, D, AC, capped, ra
def plain(v):
    p = json.loads((ROOT / f"trading-bot/portfolios/{v}_24coins/portfolio.json").read_text()); w = {hashlib.md5(s["research"]["key"].encode()).hexdigest()[:12]: s["weight"] for s in p["strategies"]}; cs = p["coin_scaling"]; U = np.array([w.get(s, 0.) for s in SI])[:, None] * p["size"] * cs["correlation_factor"] * np.array([cs["coin_scalar"][c + "USD"] for c in CO])[None] / 24; q = np.zeros((len(SI), 24)); s = 0.
    for i in range(n): dr = q * (1 + r[i]) / (1 + q * r[i]); q = np.where(np.isnan(ROW[i]), dr, ROW[i]) * (not cut[i]); s += np.abs((U * (q - dr)).sum(0)).sum()
    return s
def usual(T): t = np.abs(T).copy(); t[out] = np.nan; h = t > 1e-6; return np.nansum(t, 0) / h.sum(0), np.nanmean(t, 0)
def undone(O, AC, k):
    u = O * AC[:, None] / PX; u = u.copy(); best = np.zeros((n, 24)); cum = np.zeros((n, 24))
    for j in range(1, k + 1):
        f = np.zeros((n, 24)); f[:-j] = u[j:]; f[:-j][win[j:] != win[:-j]] = 0; cum += f; best = np.maximum(best, -np.sign(u) * cum)
    return np.divide(np.minimum(best, np.abs(u)), np.abs(u), out=np.zeros((n, 24)), where=u != 0)      # the part of the order taken back
wk = np.array((ix - pd.Timestamp("2025-01-01")).days // 7); rng = np.random.default_rng(0)
def brings(O, W, H):      # W: dollars counted of each order
    f = np.full((n, 24), np.nan); f[:-H] = PX[H:] / PX[:-H] - 1; ok = ~np.isnan(f) & ~out[:, None] & (O != 0); d = np.where(ok, W, 0); y = np.where(ok, np.sign(O) * np.nan_to_num(f) * 1e4, 0); q = pd.DataFrame({"g": (d * y).sum(1), "c": (d * K).sum(1), "d": d.sum(1)}).groupby(wk).sum().to_numpy(); b = q[rng.integers(0, len(q), (4000, len(q)))].sum(1); s = q.sum(0); return {"before cost": round(float(s[0] / s[2]), 1), "error": round(float((b[:, 0] / b[:, 2]).std()), 1), "after cost": round(float((s[0] - s[1]) / s[2]), 1)}
def band(T, b, all_hours):
    t = np.abs(T).copy(); t[out] = 0; h = np.zeros(24); ra = 0.; m = np.ones_like(t) if all_hours else t > 1e-6; m[out] = 0; us = np.divide(np.cumsum(t, 0), np.maximum(np.cumsum(m, 0), 1)); us = np.vstack([np.zeros(24), us[:-1]]); d = np.zeros((n, 24))
    for i in range(n):
        h = h * (1 + r[i]) / (1 + float((h * r[i]).sum())); go = (np.abs(T[i] - h) > b * us[i]) | (np.abs(T[i]) < 1e-6) | (np.sign(T[i]) != np.sign(h)); nw = np.where(go, T[i], h); d[i] = np.abs(nw - h); h = nw
    return np.array([d[~out & m].sum() for m in (ix.year > 0, ix.year == 2025, ix.year == 2026)])
if __name__ == "__main__":
    R = {"hours without a price, filled forward": HO, "hours counted": int((~out).sum())}; pc = lambda x: round(100 * float(x), 1); ref = json.loads((F / "checker/two_live_own.json").read_text()); days = (~out).sum() / 24
    for v in ("v28", "v8"):
        T, O, D, AC, capd, _ = bot(v); a = np.abs(O) * ~out[:, None]; tot = a.sum(); z = {}; R[v] = z; UA, UB = usual(T); pa = np.abs(D); pa = pa / np.maximum(pa.sum(1, keepdims=True), 1e-12)
        z["traded a day, % of the account"] = pc(tot / days); z["CHECK, over 1,704 days: counted as the checker; the checker's; as the bot, all hours"] = [round(100 * plain(v) / 1704, 2), next(x[v].get("true") for k, x in ref.items() if k.startswith("traded a day") and "own size" in k or k.startswith("traded a day") and "its size" in k), round(100 * float(np.abs(O).sum()) / 1704, 2)]; z["orders a day; hours at the cap of 3"] = [round(float((a > 0).sum() / days), 1), capd]; z["usual size of a coin, % of the account: middle, least, most"] = [pc(np.median(UA)), pc(UA.min()), pc(UA.max())]; z["who makes the dollars, of 100"] = {b: pc((a * pa[:, k]).sum() / tot) for k, b in enumerate(G)}
        for nm, U in (("usual size when it holds", UA), ("usual size over all hours (finding 6)", UB)):
            q = np.abs(O) / U; z["1 SMALL, " + nm] = {f"under {int(100 * b)} %": {"of 100 dollars": pc(a[q < b].sum() / tot), "of 100 orders": pc((a[q < b] > 0).sum() / (a > 0).sum())} | ({"by who, of 100 of these dollars": {g: pc((a * pa[:, k])[q < b].sum() / a[q < b].sum()) for k, g in enumerate(G)}, "adjusting a position kept, of 100 of these": pc((a * ((np.abs(T) > 1e-6) & (np.abs(T - O) > 1e-6) & (np.sign(T) == np.sign(T - O))))[q < b].sum() / a[q < b].sum())} if U is UA else {}) for b in (.1, .2, .3)}
        q = np.abs(O) / UA; un = {k: undone(O, AC, k) for k in (1, 4, 24)}
        z["2 UNDONE, of 100 dollars"] = {f"within {k} h": {"all": pc((a * x).sum() / tot), "small (under 30 %)": pc((a * x)[q < .3].sum() / a[q < .3].sum()), "large": pc((a * x)[q >= .3].sum() / a[q >= .3].sum()), "by who": {g: pc((a * x * pa[:, j]).sum() / (a * pa[:, j]).sum()) for j, g in enumerate(G)}} for k, x in un.items()}
        z["3 BRINGS, bps a dollar"] = {f"next {H} h": {"all": brings(O, a, H), "under 10 %": brings(O, a * (q < .1), H), "10 to 30 %": brings(O, a * ((q >= .1) & (q < .3)), H), "30 % and more": brings(O, a * (q >= .3), H), "undone within 4 h": brings(O, a * un[4], H), "not undone within 4 h": brings(O, a * (1 - un[4]), H)} | {g + " bars": brings(O, a * pa[:, j], H) for j, g in enumerate(G)} for H in (4, 24)}
        z["own cost a side, bps, by dollars"] = round(float((a * K).sum() / tot), 1); b0 = band(T, 0, False); z["4 A BAND WOULD SPARE, of 100 dollars"] = {nm: {f"{int(100 * b)} %": dict(zip(("all", "2025", "2026"), [pc(x) for x in 1 - band(T, b, h) / b0])) for b in (.1, .2, .3)} for nm, h in (("usual size when it holds, so far", False), ("over all hours, so far (finding 6)", True))}; z["dollars the band's count finds with no band, over the bot's"] = round(float(b0[0] / tot), 3); z["dollars by hour of the day UTC, of 100: 00:00, 01:00, the 22 others"] = [pc(a[ix.hour == 0].sum() / tot), pc(a[ix.hour == 1].sum() / tot), pc(a[ix.hour > 1].sum() / tot)]; z["orders of 00:00 taken back at 01:00, of 100 dollars of all"] = pc((a * un[1])[ix.hour == 0].sum() / tot); z["cost a year, % of the account"] = pc((a * K).sum() / 1e4 / days * 365)
    m = max(x["all"] for x in R["v28"]["4 A BAND WOULD SPARE, of 100 dollars"]["usual size when it holds, so far"].values()); R["THE QUESTION"] = "GOES ON: ask" if m > 10 else "ENDS: no band spares more than 10 %"
    (HERE / "tables/band.json").write_text(json.dumps(R, indent=1) + "\n")
    for k, x in R.items(): print(k, x if not isinstance(x, dict) else "\n   " + "\n   ".join(f"{a}: {json.dumps(b)}" for a, b in x.items()))
