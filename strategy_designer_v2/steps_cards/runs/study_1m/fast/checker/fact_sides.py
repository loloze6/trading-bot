"""B29 of the facts register, rebuilt from the replay's files without reading falls/follow.py: on shaken days the bot's bets AGAINST the last day's move earn 72 bps a unit held a day before costs since 2022 (94, 80, 46, 99, 33 by year), those that follow it 52 (19, 40, 186, -13, 17).
  CACHE=DIR VENV_PYTHON fact_sides.py   -> fact_sides.json      (needs rebuild_traded.py, fetch_mark.py, rerun_intraday.py; CACHE/by_coin.csv)
A BET: one strategy's position on one coin at midnight, at the strategy's weight. AGAINST: its sign is the other way from the coin's own move of the day just closed (Kraken, joined); FOLLOWS: the same way. Its gain: the strategy's gain on the coin that day, costs given back.
SHAKEN: the mean over the 25 coins of (mean |hourly move| of 24 h / of 30 days) at midnight, in the highest fifth of the midnights of the 365 days before.
bps A UNIT HELD: gain / money held. Two counts: by money (all days together, error from days) and ONE VOTE A DAY (each day's bps, then the mean).
COSTS: each coin's and year's own (250 USD) on 82 % of the trades, and funding. A trade that opens belongs to the bet that follows it, one that closes to the bet before; between two bets, half each; made and undone inside a day without a bet at midnight: apart. SIZE: the whole bot's 20 % worst fall.
Asked before the result: both sides by year; net; the two factors, 2022-26 and 2025-26; the highest quarter and third; without the 10 best days; at Kraken's mark; the same on the other days; net positions coin by coin instead of strategy by strategy; is the gap between the sides itself told from 0.
HOLDS if against is above 0 by 2 errors with one vote a day, above 0 each year, and before the followers; MORE WEAKLY if the gap between the two sides is not told from 0. Nothing is chosen from it.
Why this can't leak: state, side and position are known at midnight, the gain is the day after; 2022-01 to 2026-08-31, read before."""
import hashlib, json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from my_judge import COINS, DATA
import rebuild_traded as T
from cost_mark import costs, size
from mark_reprice import closes
P, _, _, Wt = pd.read_pickle(T.CACHE / "keep.pkl"); D1 = pd.Timedelta("1D"); days = pd.date_range("2022-01-01", "2026-08-31")
def kr(bar): return pd.DataFrame({c + "USD": s[~s.index.duplicated()] for c in COINS for d in [pd.read_csv(DATA / f"kraken_{c}USD_{bar}.csv", usecols=["timestamp", "close"])] for s in [pd.Series(d.close.to_numpy(), pd.to_datetime(d.timestamp.str[:19]))]})
H = kr("1h")["2020":"2026-08-31 23:59"].asfreq("h").ffill(limit=6); a = H.pct_change(fill_method=None).abs(); X = (a.rolling(24, min_periods=20).mean() / a.rolling(720, min_periods=600).mean()).mean(axis=1); X = X[X.index.hour == 23]; X.index = X.index.normalize() + D1      # known at the midnight that begins the day
DAY = kr("1d")["2021":"2026-08-31"].asfreq("D"); LASTDAY = (DAY / DAY.shift(1) - 1).shift(1)
def shaken(q): return pd.Series({d: X[d] > X[d - 365 * D1:d - D1].quantile(q) for d in days if d in X.index})
def rows():
    E = {}
    for c in COINS:
        for b in ("1d", "4h", "1h"): L, M = closes(c, b); E.setdefault(b, {})[c + "USD"] = (M / M.shift(1) - L / L.shift(1)).fillna(0)
    E = {b: pd.concat(v) for b, v in E.items()}; out = []
    for k, w in Wt.items():
        s, z = T.W[k]["test"]["start"], T.W[k]["test"]["end"]
        for h, v in w.items():
            q = P[h]; dd = q.index.get_level_values(0); q = q[(dd >= s) & (dd <= z)] * v; bar = T.ROWS[h]["bar"]
            if bar == "1d": q["fix"] = q.prev_pos * E[bar].swaplevel().reindex(q.index).fillna(0)
            else: x = pd.read_pickle(T.CACHE / "bars" / (hashlib.md5(h.encode()).hexdigest()[:12] + ".pkl")); x = x[x.window == f"w{k + 1}"].copy(); x["t"] = pd.to_datetime(x.timestamp).dt.tz_localize(None); x = x.sort_values(["coin", "t"]); hold = x.groupby("coin").position.shift(1).fillna(0); g = pd.Series(hold.to_numpy() * E[bar].reindex(pd.MultiIndex.from_arrays([x.coin, x.t])).fillna(0).to_numpy()).groupby([x.t.dt.normalize().to_numpy(), x.coin.to_numpy()]).sum(); g.index.names = ["day", "coin"]; q["fix"] = g.reindex(q.index).fillna(0) * v
            q = q.reset_index().sort_values(["coin", "day"]); q["next"] = q.groupby("coin").prev_pos.shift(-1).fillna(0); q["h"], q["w"], q["bar"] = h, k, bar; out.append(q)
    return pd.concat(out, ignore_index=True)
def st(v): v = v.dropna(); return [round(float(v.mean()), 1), round(float(v.std() / len(v) ** .5), 1), len(v)] if len(v) > 2 else [len(v)]
def money(g, x="gross"): d = g.groupby("day").agg(s=(x, "sum"), m=("abs", "sum")); r = d.s.sum() / d.m.sum(); return [round(1e4 * r, 1), round(1e4 * float(((d.s - r * d.m) ** 2).sum() ** .5 / d.m.sum()), 1)]
def vote(g, x="gross"): d = g.groupby("day").agg(s=(x, "sum"), m=("abs", "sum")); return 1e4 * d.s / d.m
if __name__ == "__main__":
    R = rows(); sl = T.COST["slippage_bps"]; eng = R.coin.map({c + "USD": (T.COST["fee_bps"] + sl.get(c + "USD", sl["default"])) / 1e4 for c in COINS}); C = costs("{}"); own = np.array([C[k] for k in zip(R.coin, R.day.dt.year)]) * 1e-4; F = pd.concat({c + "USD": T.rates(c, days) for c in COINS}); R["gross"] = R.ret + R.turn * eng; R["mk"] = R.gross + R.fix; R["fund"] = R.prev_pos * F.reindex(pd.MultiIndex.from_arrays([R.coin, R.day])).to_numpy(); R["cost"] = R.turn * own * .82; R["abs"] = R.prev_pos.abs()
    ld = LASTDAY.stack(); R["ld"] = ld.reindex(pd.MultiIndex.from_arrays([R.day, R.coin])).to_numpy(); nd = (DAY / DAY.shift(1) - 1).stack(); R["nd"] = nd.reindex(pd.MultiIndex.from_arrays([R.day, R.coin])).to_numpy(); sg = lambda p, m: np.where((np.abs(p) < 1e-12) | ~np.isfinite(m) | (m == 0), "none", np.where(np.sign(p) == np.sign(m), "follows", "against")); R["side"], R["side2"] = sg(R.prev_pos, R.ld), sg(R.next, R.nd); n = R.groupby("day").coin.nunique(); N = R.day.map(n)
    out = {"bets": "a strategy's position on a coin at midnight; [bps, error, days]", "bet-days": int((R["abs"] > 1e-12).sum()), "without a side (no move the day before, or no price)": int(((R["abs"] > 1e-12) & (R.side == "none")).sum())}; B = R[R["abs"] > 1e-12]
    whole = ((R.gross - R.cost - R.fund) / N).groupby(R.day).sum(); wm = ((R.mk - R.cost - R.fund) / N).groupby(R.day).sum(); S, SM = size(whole), size(wm); tr = (R.turn * .82 / N).groupby(R.day).sum()
    def two(net, traded, s, a_, z): x, t = net[a_:z], traded[a_:z]; k = len(x); return {"net bps a dollar": round(1e4 * float(x.sum() / t.sum()), 1), "% traded a day": round(100 * s * float(t.sum()) / k, 1), "% a day": round(100 * s * float(x.sum()) / k, 3)}
    out["THE WHOLE BOT, last trade: size; since 2022; from 2025"] = [S, two(whole, tr, S, "2022", "2026"), two(whole, tr, S, "2025", "2026")]; out["the whole bot at Kraken's mark"] = [SM, two(wm, tr, SM, "2022", "2026"), two(wm, tr, SM, "2025", "2026")]
    def table(q, more=False):
        sh = shaken(q); on = sh.index[sh]; b = B[B.day.isin(on)]; o = {"shaken days": int(len(on)), "by year": sh.groupby(sh.index.year).sum().to_dict()}
        for side in ("against", "follows"):
            g = b[b.side == side]; v = vote(g); o[side] = {"share of the money held, %": round(100 * float(g["abs"].sum() / b["abs"].sum())), "by money, before costs": money(g), "ONE VOTE A DAY": st(v), "by year, by money": {int(y): money(z) for y, z in g.groupby(g.day.dt.year)}, "by year, one vote a day": {int(y): st(z) for y, z in v.groupby(v.index.year)}, "2025-26, one vote": st(v["2025":])}
            if more: d = g.groupby("day").agg(s=("gross", "sum"), m=("abs", "sum")); top = d.s.sort_values(ascending=False).index[:10]; o[side]["without its 10 best days: by money, one vote"] = [money(g[~g.day.isin(top)]), st(v.drop(v.sort_values(ascending=False).index[:10]))]; o[side]["at Kraken's mark: by money, one vote"] = [money(g, "mk"), st(vote(g, "mk"))]; o[side]["days above 0, of 100"] = round(100 * float((v > 0).mean()))
        x, y = (vote(b[b.side == s]) for s in ("against", "follows")); d = (x - y).dropna(); o["against less follows, same days, one vote"] = st(d); return o, b, on
    o, b, on = table(.8, True); out["SHAKEN, highest fifth"] = o; out["highest quarter"], out["highest third"] = table(.75)[0], table(2 / 3)[0]
    q = B[~B.day.isin(on)]; out["the other days"] = {s: {"by money": money(q[q.side == s]), "one vote": st(vote(q[q.side == s]))} for s in ("against", "follows")}
    c1, c2 = R.side != "none", R.side2 != "none"; hot, hot2 = R.day.isin(on), (R.day + D1).isin(on); fac = {}
    for side in ("against", "follows"):                      # a trade: to the bet before it if it closes, to the bet after it if it opens, half each between two bets
        sh1 = np.where(c1 & c2, .5, np.where(c1, 1., 0.)) * ((R.side == side) & hot); sh2 = np.where(c1 & c2, .5, np.where(c2, 1., 0.)) * ((R.side2 == side) & hot2); g = (R.side == side) & hot
        for lab, col, s in (("last trade", "gross", S), ("mark", "mk", SM)):
            net = ((R[col] * g - R.fund * g - R.cost * (sh1 + sh2)) / N).groupby(R.day).sum().reindex(whole.index).fillna(0); t = (R.turn * .82 * (sh1 + sh2) / N).groupby(R.day).sum().reindex(whole.index).fillna(0); held = float((R["abs"] * g / N).sum()); u = lambda a_, z: round(1e4 * float(net[a_:z].sum()) / float((R["abs"] * g / N)[(R.day >= a_) & (R.day <= z + "-12-31")].sum()), 1); hd = (R["abs"] * g / N).groupby(R.day).sum().reindex(whole.index).fillna(0); r = net.sum() / hd.sum(); fac[f"{side}, {lab}"] = {"since 2022": two(net, t, s, "2022", "2026"), "from 2025": two(net, t, s, "2025", "2026"), "net, bps a unit held a day, error": [round(1e4 * float(r), 1), round(1e4 * float(((net - r * hd) ** 2).sum() ** .5 / hd.sum()), 1)], "by year": {y: u(str(y), str(y)) for y in range(2022, 2027)}, "error of its % a day": [round(100 * s * float(net[k:].std() / len(net[k:]) ** .5), 3) for k in ("2022", "2025")], "money held on a shaken day, % of the account": round(100 * s * float(hd[hd > 0].mean()), 1)}
    out["NET, the two factors at the bot's size"] = fac
    Z = R.groupby(["day", "coin"])[["prev_pos", "gross"]].sum().reset_index(); Z["abs"] = Z.prev_pos.abs(); Z = Z[Z["abs"] > 1e-12]; Z["ld"] = ld.reindex(pd.MultiIndex.from_arrays([Z.day, Z.coin])).to_numpy(); Z["side"] = sg(Z.prev_pos, Z.ld); Z = Z[Z.day.isin(on)]; out["net position a coin instead"] = {s: {"by money": money(g), "one vote": st(vote(g)), "by year, by money": {int(y): money(z)[0] for y, z in g.groupby(g.day.dt.year)}} for s, g in Z.groupby("side") if s != "none"}
    bl = b[b.side == "against"]; out["against: longs after a fall, shorts after a rise; by money, by year"] = [{"all": money(z), **{int(y): money(k)[0] for y, k in z.groupby(z.day.dt.year)}} for z in (bl[bl.prev_pos > 0], bl[bl.prev_pos < 0])]; out["by bar, against and follows, by money"] = {k: [money(b[(b.bar == k) & (b.side == s)]) for s in ("against", "follows")] for k in ("1d", "4h", "1h")}
    pd.to_pickle(R, T.CACHE / "fact_sides.pkl"); print(json.dumps(out, indent=1)); T.Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
