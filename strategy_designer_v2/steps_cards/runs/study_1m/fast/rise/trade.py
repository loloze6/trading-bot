"""Dig 1, last part: how long does what the signals say last, and what would it give traded on the few coins that move most for their cost? AN OBSERVATION, 2022-01 to 2026-08, each year apart; no rule is proposed or chosen.   VENV_PYTHON rise/trade.py -> rise/trade.json, rise/trade.md
Written after table.md, days.md and wrong.md were read (wrong.md: the right days are made in their first 8 hours, the wrong ones later), before anything here was computed (2026-12-24).
SAYERS: the four signals of the same sign in all five years at 4 hours (model, agitation, falls, crowd), contracts (the same at 24), takers, and `together` = the mean of all 20 ranks, each turned. The WAY of a signal over a hold = the sign of its link with the average coin's next move of that hold in the OTHER years; `together, past` learns its ways on the years BEFORE only (from 2023), as one could have lived it. The four were noticed on these same years: their gains here are too kind.
  Each sayer is put again on its rank among its own last 180 days (-1 to 1); it speaks when that rank, turned, is over 2/3 (long) or under -2/3 (short).
1 HOW LONG IT LASTS: `together`, turned with the 24-hour ways, every hour: link with the average coin's move in hours 1-4, 5-8, 9-16, 17-24, 25-48 after; errors by 300 slides inside the year. Also right of 100 when it speaks.
2 THE TRADE: holds of 4, 8, 24 hours from 00:00 UTC, one after the other; in one hour late (what is known at H is traded at the close of H+1) and out one hour late; way x coin's move, less the coin's cost in and out of that year (spread/by_coin.csv), less the funding paid by longs (Binance's). Each bet pays its cost in full, also when the next is the same way.
  COINS: the 5 with the largest usual daily move over their cost in and out, chosen from the year BEFORE (2022: the second half of 2021's moves and 2022's costs), against all of ours. Equal dollars.
  FACTORS (rule 21): net bps a dollar traded (= a bet's net / 2) x dollars traded a day over the account (one account on when it speaks); the product is % a day. RIGHT of 100 = bets whose coins moved the way said, average coin of the set; NEEDED = the right share at which the same bets, right and wrong ones of the size seen, pay their cost.   Error of the net: the bets slid against the moves inside the year, 300 times.
CELLS: 7 sayers and 1 past x 3 holds x 2 sets, five years. ALWAYS LONG on the same coins is beside them.
GUESS: what is said is gone after 8 hours; right 52 to 54 of 100; at 4 hours the cost takes all; the 5 coins lose less than the 25; nothing stands in 2025-26.
Why this can't leak: ranks look back only, the bet opens an hour later, coins come from the year before. The ways of all but `together, past` come from other years, later ones included: this flatters, and is said."""
import json
from pathlib import Path
import numpy as np, pandas as pd
import observe as O, fetch as F
D = pd.read_pickle(F.D / "signals.pkl"); R, C, YEARS = D["rank"], D["close"], O.YEARS; Y = R.index.year; rng = np.random.default_rng(4); own = lambda s: (2 * s.rolling(4320, min_periods=1440).rank(pct=True) - 1)
cost = pd.read_csv(O.HERE.parent / "spread/by_coin.csv", index_col=0).iloc[:, :5].apply(lambda s: pd.to_numeric(s.astype(str).str.split(" ").str[0], errors="coerce")) / 1e4; fund = pd.read_pickle(F.D / "funding.pkl"); fund.index = fund.index.round("h"); paid = fund.groupby(level=0).last().reindex(C.index).fillna(0).cumsum()
daily = C[C.index.hour == 0].pct_change(fill_method=None).abs(); few = {}
for k in YEARS: m = daily[str(k - 1)]; v = m.median().where(m.notna().sum() >= 120) / (2 * cost[str(max(k - 1, 2022))]); few[k] = list(v.dropna().sort_values(ascending=False).index[:5])
def after(a, b): return O.avg(C.shift(-b) / C.shift(-a) - 1).reindex(R.index)
def link(s, f, m): x = pd.concat([s[m], (f[m] / (D["usual"][m])).clip(-1e9, 1e9)], axis=1).dropna(); return x.iloc[:, 0].corr(x.iloc[:, 1].clip(*x.iloc[:, 1].quantile([.005, .995])))
def ways(h, past=False): f = after(0, h); L = pd.DataFrame({s: {k: link(R[s], f, Y == k) for k in YEARS} for s in R}); return pd.DataFrame({k: np.sign(L.loc[[z for z in YEARS if (z < k if past else z != k)]].mean()) for k in YEARS}).T
W = {h: ways(h) for h in (4, 8, 24)}; P = {h: ways(h, True) for h in (4, 8, 24)}
def turned(T): return R * T.reindex(Y).set_axis(R.index)
def together(T): t = turned(T); return own(t.mean(axis=1).where(t.notna().sum(axis=1) >= 10))
# 1
J = together(W[24]); last = {}
for n, (a, b) in {"1-4": (0, 4), "5-8": (4, 8), "9-16": (8, 16), "17-24": (16, 24), "25-48": (24, 48)}.items():
    f = after(a, b) / (b - a) ** .5 / D["usual"]; f = f.clip(-4, 4); last[n] = {}; T = []
    for k in YEARS:
        x = pd.concat([J[Y == k], f[Y == k]], axis=1).dropna().to_numpy(); r = np.corrcoef(x.T)[0, 1]; z = np.array([np.corrcoef(np.roll(x[:, 0], i), x[:, 1])[0, 1] for i in rng.integers(len(x) // 20, len(x) * 19 // 20, 300)]); s = np.abs(x[:, 0]) > 2 / 3; up = x[:, 1] - x[:, 1].mean(); last[n][str(k)] = [round(r, 3), round(r / z.std(), 1), round(100 * np.mean(np.sign(x[s, 0]) == np.sign(up[s])))]; T.append((r, z))
    last[n]["all"] = [round(np.mean([t[0] for t in T]), 3), round(np.mean([t[0] for t in T]) / np.mean([t[1] for t in T], 0).std(), 1), round(np.mean([last[n][str(k)][2] for k in YEARS]))]
# 2
def trade(s, h, name):
    s = s[s.index.hour % h == 0]; w = np.sign(s).where(s.abs() > 2 / 3, 0).where(s.notna()); go = (C.shift(-h - 1) / C.shift(-1) - 1).reindex(s.index); fp = (paid.shift(-h - 1) - paid.shift(-1)).reindex(s.index); o = {}
    for n in ("5 coins", "all ours"):
        o[n] = {}
        for k in YEARS:
            i = s.index.year == k; cs = few[k] if n == "5 coins" else [c for c in C if np.isfinite(cost.loc[c, str(k)]) and go[c][i].notna().any()]; g = go.loc[i, cs]; ok = g.notna().any(axis=1) & w[i].notna(); ww, gg = w[i][ok].to_numpy(), (g[ok].mean(axis=1)).to_numpy(); ff = fp.loc[i, cs][ok].mean(axis=1).to_numpy(); cc = 2 * cost.loc[cs, str(k)].mean(); on = ww != 0
            if on.sum() < 20: o[n][str(k)] = None; continue
            net = lambda ww: (ww * (gg - ff) - cc * (ww != 0)).sum() / (ww != 0).sum(); a = ww * gg; r = a[on] > 0; e = np.std([net(np.roll(ww, j)) for j in rng.integers(5, len(ww) - 5, 300)]); wi, lo = a[on][r].mean(), -a[on][~r].mean()
            o[n][str(k)] = {"bets": int(on.sum()), "right": round(100 * r.mean()), "needed": round(100 * (cc + lo) / (wi + lo)), "gross bps a bet": round(1e4 * a[on].mean(), 1), "net bps a dollar traded": round(1e4 * net(ww) / 2, 1), "error": round(1e4 * e / 2, 1), "traded a day": round(2 * on.sum() * h / 24 / len(ww) * 24 / h, 2), "% a day": round(100 * net(ww) * on.sum() / (len(ww) * h / 24), 3), "long, gross bps": round(1e4 * gg[ww > 0].mean(), 1) if (ww > 0).any() else None, "short, gross bps": round(-1e4 * gg[ww < 0].mean(), 1) if (ww < 0).any() else None}
    return o
if __name__ == "__main__":
    out = {"few": few, "how long it lasts: link, errors, right of 100": last, "trades": {}}; t = f"Observed, 2022-01 to 2026-08: proves nothing alone.\n\nThe 5 coins, chosen from the year before: {few}\n\n| Hours after | " + " | ".join((*map(str, YEARS), "all")) + " |\n|" + "---|" * 7 + "\n" + "\n".join(f"| {n} | " + " | ".join(f"{v[k][0]:+.3f} ({v[k][1]:+.1f}) {v[k][2]}" for k in (*map(str, YEARS), "all")) + " |" for n, v in last.items()) + "\n(link of `together` with that stretch, errors from 0, right of 100 when it speaks)\n"
    for h in (4, 8, 24):
        q = turned(W[h]); X = {s: own(q[s]) for s in ("model", "agitation", "falls", "crowd", "contracts", "takers")} | {"together": together(W[h]), "together, past": together(P[h]).where(Y >= 2023), "always long": pd.Series(1.0, R.index)}; X["falls"] = X["falls"].where(R["falls"].notna()); t += f"\n**Hold {h} hours**: right / needed; net bps a dollar traded (error) x dollars traded a day = % a day\n\n| Sayer | Coins | " + " | ".join(map(str, YEARS)) + " |\n|" + "---|" * 7 + "\n"
        for s, x in X.items():
            r = out["trades"][f"{s}|{h}"] = trade(x, h, s); t += "\n".join(f"| {s} | {n} | " + " | ".join(f"{v['right']} / {v['needed']}; {v['net bps a dollar traded']:+.0f} ({v['error']:.0f}) x {v['traded a day']:.1f} = {v['% a day']:+.2f}" if (v := r[n][str(k)]) else "" for k in YEARS) + " |" for n in r) + "\n"
    (O.HERE / "trade.json").write_text(json.dumps(out, indent=1, default=str) + "\n"); (O.HERE / "trade.md").write_text(t); print(t)
