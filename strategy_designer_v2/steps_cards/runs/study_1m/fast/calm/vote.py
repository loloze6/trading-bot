"""Dig 2, seventeenth look: all the daily ideas ever tried, failures in, as ONE VOTE on the market's day.   VENV_PYTHON calm/vote.py   -> calm/tables/vote*.csv
Written after hind.py's table (their common choice of days: t 5.6 before costs in 2022-26) and before this one's. An OBSERVATION on days already seen; ideas were written by people and models who had read these years: the level is flattered by an unknown amount, and only days since 2026-09-01, unread, can judge it.
VOTE of a day = mean over the daily ideas with 100 days held before 2022 of (net side at midnight less its own mean before 2022) / swing of (net side x average coin's day) before 2022. All figures of scale from before 2022. REST = the same once the ten plain things are out (fit before 2022).
POSITION = vote / its own swing before 2022, held within 2, in the average of our 25 coins, long or short, renewed at midnight. Gain from midnight to midnight; LATE = from 01:00 to 01:00 UTC. Costs: average over coins of the true cost of the year (spread/by_coin.csv) from 2022, 9.5 bps before; a long pays 2.37 bps a day, a short receives nothing.
 Table: by year and pooled: Sharpe before costs, net, net and late; both factors (net bps a dollar traded, % of the account traded a day at a position of 1 on average), days up, link with the bot. Votes: ALL ideas; only those NOT in the bot; only FIRST ideas (no parent). Groups of roots: the ideas' families (first idea's number) counted; the vote of families (each family one voice).
 LUCK: the vote slid by 60 days or more, 300 times, net Sharpe 2022-26.
 LEAVE OUT: the vote without the 5 % best days; without the 3 families that weigh most.
EXPECTED: net Sharpe near 1.2 in 2022-24, 0.7 since; link with the bot 0.6; one voice a family about the same."""
import warnings; warnings.filterwarnings("ignore")
import json, numpy as np, pandas as pd
import hind as H, look1 as L, look5 as F, fast
from look1 import T, HERE
from look4 import save
K, Q, M = H.market(); S = pd.read_pickle(H.CA); nm = {n.split("_run__")[-1] for n in json.loads((HERE.parent / "bot_held_by_window.json").read_text())["names"].values()}; P = {}
for k, e in S.items():
    if not k.endswith("_1d"): continue
    e = e.reindex(Q.index); o = e[:"2021"].dropna()
    if (o != 0).sum() < 100: continue
    sd = (o * M.reindex(o.index)).std()
    if sd > 0: f, r = H.split(e, Q); P[k] = ((e - o.mean()) / sd, (r - r[:"2021"].mean()) / sd)
HP = pd.concat([fast.panel("1h")["close"], fast.panel("1h", observe=True)["close"]["2022":]]); HP = HP[~HP.index.duplicated()]; at = lambda h: HP[HP.index.hour == h].pipe(lambda x: x.set_axis(x.index.normalize())); m1 = at(0).pct_change(fill_method=None).shift(-1).clip(-.9, 3).mean(axis=1).reindex(Q.index)     # close of the 00:00 bar = 01:00 UTC, to the next day's
C1 = L.cost().mean(); cost = pd.Series(np.where(Q.index.year >= 2022, Q.index.year.map(lambda y: C1.get(y, 9.5)), 9.5), Q.index) * 1e-4; bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; sh = lambda x: float(x.mean() / x.std() * 365 ** .5); fam = lambda k: k.split("_")[0].split(".")[0]
def run(V):
    p = (V / V["2018":"2021"].std()).clip(-2, 2).fillna(0); t = p.diff().abs().fillna(0); c = t * cost + p.clip(lower=0) * .000237; return p, t, p * M, p * M - c, p * m1 - c
G = {"all ideas, whole": pd.DataFrame({k: v[0] for k, v in P.items()}), "all ideas, REST": pd.DataFrame({k: v[1] for k, v in P.items()})}; w, r = G["all ideas, whole"], G["all ideas, REST"]; out = [k for k in r if k not in nm]; first = [k for k in r if k.count(".") == 0]; fs = pd.Series({k: fam(k) for k in r}); G |= {"not in the bot, REST": r[out], "first ideas, REST": r[first], "first ideas, whole": w[first]}; V = {k: v.mean(axis=1) for k, v in G.items()}; V["one voice a family, REST"] = r.T.groupby(fs).mean().T.mean(axis=1); V["one voice a family, whole"] = w.T.groupby(fs).mean().T.mean(axis=1); big = fs.value_counts(); con = {g: float(H.tim(r[fs.index[fs == g]].sum(axis=1), M, "2022", "2026-08").sum()) for g in big.index}; top = sorted(con, key=con.get)[-3:]; V["REST without its 3 best families"] = r[[k for k in r if fs[k] not in top]].mean(axis=1); print("ideas", len(r.columns), "first", len(first), "families", len(big), "| three best families", {g: (int(big[g]), round(100 * con[g] / sum(con.values()))) for g in top}, "| families above 0", sum(v > 0 for v in con.values()))
R = []; Y = {"2018-21": ("2018-09", "2021"), "2022-26": ("2022", "2026-08-30"), **{str(y): (str(y), str(y) if y < 2026 else "2026-08-30") for y in range(2022, 2027)}}
for n, v in V.items():
    p, t, g, net, late = run(v)
    for y, (a, b) in Y.items(): j = pd.concat([net[a:b], bot], axis=1).dropna(); R.append({"vote": n, "years": y, "before costs": round(sh(g[a:b]), 2), "net": round(sh(net[a:b]), 2), "net, late": round(sh(late[a:b]), 2), "t of net, late (weeks)": round(H.tw(late[a:b].dropna()), 1), "net bps a dollar traded": round(1e4 * float(net[a:b].sum() / t[a:b].sum()), 1), "% traded a day, average position 1": round(100 * float(t[a:b].mean() / p[a:b].abs().mean())), "net side": round(float(p[a:b].mean()), 2), "link with the bot": round(float(j.corr().iloc[0, 1]), 2) if len(j) > 60 else None})
O = pd.DataFrame(R); pd.set_option("display.width", 260); save(R, "vote"); rng = np.random.default_rng(4)
for n in ("all ideas, REST", "one voice a family, REST"):
    p, t, g, net, late = run(V[n]); z = V[n]["2022":"2026-08-30"]; sl = []
    for _ in range(300): x = V[n].copy(); x["2022":"2026-08-30"] = np.roll(z, int(rng.integers(60, len(z) - 60))); sl.append(sh(run(x)[4]["2022":"2026-08-30"]))
    l = late["2022":"2026-08-30"]; d = l.drop(l.nlargest(len(l) // 20).index); print(n, "| net late Sharpe", round(sh(l), 2), "slid 50, 95, 99", np.round(np.quantile(sl, [.5, .95, .99]), 2), "| without the 5 % best days", round(sh(d), 2), "| worst fall at 20 % a year of swing", round(100 * fast.fall(l * .2 / 365 ** .5 / l.std(), 1)))
pd.DataFrame({k: v.round(4) for k, v in V.items()}).to_csv(T / "vote_days.csv.gz", compression={"method": "gzip", "mtime": 0})
