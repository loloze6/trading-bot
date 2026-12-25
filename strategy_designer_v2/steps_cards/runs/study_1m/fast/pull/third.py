"""Dig 18, pull: the table of finding 74 for the 33 strategies today's rules choose on whole records, beside v8 and v28 (asked by the study session, 25 December). No name, no proposal: chosen on these same years. Written before any figure.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore pull/third.py   -> tables/third.csv, third.json
All three alike: whole records (common record + filled windows, spot prices), each sized by the rule's own steps (path_to_live.at_same_risk: the coin and correlation factors, then a 20 % planned worst fall), measured costs.
NOT as finding 74: 19 of the bot's 24 coins (the five others have no record of the 9 strategies that enter), spot prices, and the size is worked out alike for all three, not the live file's. v8 and v28 stand beside on the same footing, so the lead can be compared, not the level.
Costs twice: every strategy's trade charged (too dear), and one order a coin a day, the change of the summed position from close to close (too cheap: trips inside a day vanish). The truth, hour by hour, is between.
CHECKS: v28 and v8 rows present for all their strategies; no day after 2026-08-31.
EXPECTED: the 33 are v28's near twin (link over 0.95), its lead over v8 within one error of v28's.   Why this can't leak: finished days, weights fixed."""
import sys; sys.argv = ["whole.py", "x"]
from pathlib import Path; H = Path(__file__).resolve().parent; sys.path.insert(0, str(H)); import whole as w
import json, tempfile, numpy as np, pandas as pd; sys.path[:0] = [str(H.parents[3] / p) for p in ("orchestration/path_to_live/helper", "common")]
import path_to_live as pl, portfolio_book as pb, backtest as bt
V = w.V.parent; wt = lambda v: {b["key"]: b["weight"] for b in json.loads((V / v / "portfolio.json").read_text())["books"]}
q = pd.read_csv(H / "tables/whole_b_who.csv"); q = q[(q.records == "whole") & q.chosen]; assert len(q) == 33
P = {"v8": wt("v8"), "v28": wt("v28"), "the 33": dict(zip(q.book, q.weight))}
C = set(w.cn.common_record_coins()); live = [c[:-3] for c in json.loads((V / "v28/path_to_live.json").read_text())["2"]["live_coins"]]; coins = [c for c in live if c in C]; assert len(coins) == 19
A = []
for k in sorted(set().union(*P.values())):
    d = bt.book_days(w.up.record_dir(w.jr.ROWS[k]), coins).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]]; m = w.missing(k); d = d if m is None else pd.concat([d, m]); d = d[~d.index.duplicated()].reset_index(); d = d[d.coin.isin([c + "USD" for c in coins])].assign(book=k); assert len(d); A.append(d)
D = pd.concat(A); assert D.day.max() <= pd.Timestamp("2026-08-31"); rows0 = {k: w.jr.ROWS[k] for k in set().union(*P.values())}
bt.coin_days = lambda v, cl: (D[D.book.isin(P[v])].copy(), P[v]); bt.version_books = lambda v: (P[v], {k: rows0[k] for k in P[v]})
class Net(pb.Book):
    """one order a coin a day: the trade of a day = the change of the summed position between two closes"""
    def daily(self, w=None, K=None):
        W = pd.Series(self.weights).reindex(self.R.columns).fillna(0.); a = (self.P * W).sum(axis=1).unstack().fillna(0.); t = (a.shift(-1).fillna(a) - a).abs().stack().reindex(self.R.index).fillna(0.)
        T, s = self.T, (self.T * W).sum(axis=1); f = (t / s.where(s > 1e-12)).fillna(0.)      # the summed trades of the coin-day brought to the netted one; the return before costs is unchanged below
        g = (self.T * W).where(self.R.notna(), 0.).sum(axis=1) * self.m * self.engine; have = self.R.notna(); gross = (self.R.fillna(0.) * W).sum(axis=1) * self.m + g
        size = {}; al = (self.P * W).sum(axis=1) * self.m; u, ratio = bt.units(al, self.money, self.unit); h = al.abs() > 1e-12; no = (al.abs() * self.money)[h].groupby(self.coin[h.to_numpy()]).median(); size = {c: bt.order_size(no.get(c, 0)) for c in set(self.coin)}
        me = np.array([self.venue[c]["fee"] + .5 * self.venue[c]["spread"] + self.venue[c][f"slip{size[c]}"] for c in self.coin]); n = gross * ratio - s * f * self.m * ratio.abs() * me
        return n[(have & (W > 0)).any(axis=1)].groupby(level="day").mean()
def main():
    file = json.loads(pb.LIVE.read_text()); R, S, out = [], {}, {}
    for c, K in (("every trade charged", pb.Book), ("one order a coin a day", Net)):
        z = {}
        for n in P:
            with tempfile.TemporaryDirectory() as t: f = Path(t) / "p.json"; f.write_text(json.dumps({**file, "research_version": n, "coins": [x + "USD" for x in coins]})); b, fa = pl.at_same_risk(K(portfolio=f), pl.COSTS)
            z[n] = b.daily(); x = z[n]["2022":]; e = lambda s: f"{s.mean() * 365000:+.0f} ({s.std() / len(s) ** .5 * 365000:.0f})"
            R.append({"costs": c, "portfolio": n, "strategies": len(P[n]), "euros a year on 1,000, 2022-26": e(x), "2022-24": e(x[:"2024"]), "2025-26": e(x["2025":]), **{str(y): round(g.mean() * 365000) for y, g in x.groupby(x.index.year)}, "% a year 2022-26": round(100 * ((1 + x).prod() ** (365 / len(x)) - 1), 1), "2025-26 %": round(100 * ((1 + x["2025":]).prod() ** (365 / len(x["2025":])) - 1), 1), "worst fall 2022-26 %": round(100 * pb.measures(x)["worst_fall"], 1), "2016-21, % a year": round(100 * pb.measures(z[n][:"2021"])["yearly"], 1), "worst fall all years %": round(100 * pb.measures(z[n])["worst_fall"], 1), "size": fa["max_drawdown_factor"]})
        x = pd.DataFrame(z).dropna()["2022":]; s = x / x.std() * x["v8"].std(); o = {"links": x.corr().round(3).to_dict()}
        for a, b in (("v28", "v8"), ("the 33", "v8"), ("the 33", "v28")):
            g = s[a] - s[b]; o[f"{a} less {b}, equal swing, euros a year"] = {p: f"{v.mean() * 365000:+.0f} ({v.std() / len(v) ** .5 * 365000:.0f})" for p, v in (("2022-26", g), ("without 2022", g["2023":]), ("2025-26", g["2025":]))}
        out[c] = o; S[c] = pd.DataFrame(z)
    R = pd.DataFrame(R); R.to_csv(H / "tables/third.csv", index=False); (H / "tables/third.json").write_text(json.dumps(out, indent=1) + "\n"); pd.concat(S, axis=1).to_pickle(w.O / "third_daily.pkl"); print(R.T.to_string()); print(json.dumps(out, indent=1))
if __name__ == "__main__": main()
