"""Dig 3, step 2: the map. Written and committed before any figure was seen (2026-12-24). Observation of 2022-01 to 2026-08: facts, not verdicts; these years prove nothing alone.
  VENV_PYTHON -W ignore cells/map.py     -> tables/one_way.csv, two_way.csv, full.csv, answers.json
THE UNIT: net gain a dollar traded, in bps = (gain - the coin's own cost of the year - funding) / dollars traded in and out. Inside a family every effect trades the same dollars over the 5 years (so that a rule that trades much does
  not speak for the others); the bot's strategies keep the replay's weights. Year = year of entry. Error: trades of one day are one case.
THE CELLS: 9 sources x ( all | MOVE 5 | SIZE 5 | HOUR 6 | SIDE 2 ) = 171 one-way cells; source x MOVE x SIZE x SIDE = 450, THE MAP; with HOUR 2,700. Each by year. A cell-year counts if trades were opened on 20 days or more.
  MOVE 0 to 4: usual daily move over the cost in and out (limits 9.4, 13.1, 17.1, 22.6); SIZE 0 to 4: expected next 4 hours against the year before; HOUR block 0 = 00 to 04 UTC.
QUESTIONS, and how each is answered:
 1 WHERE is something left after cost? The one-way table, by year.
 2 HOW MANY GOOD CELLS IS LUCK? Good = net above 0 at 2 errors, in a year. Counted really, and on 40 deals of the days inside each year (same trades, other days' prices, same errors and costs).
 3 IS A GOOD CELL GOOD AGAIN? From each year to the next: rank link of the cells' net, and of their gain before cost (the net is flattered: a dear cell stays dear); and the net, the year after, of the cells good this year, against
   all cells, and against the same choice made on dealt days.
 4 DO THE HOURLY TRADES GAIN WITH THE SIZE EXPECTED, as to 2021 (Sharpe 0.09, 0.58, 0.82, 1.82, 1.73 from small to large)? `bot 1h` by SIZE, by year.
 5 THE TWO FACTORS (rule 21): net a dollar; dollars traded a day if the account is spread over the cell's trades open together (= 48 / average hours held); their product. An upper view: overlaps between effects are one trade.
EXPECTED: MOVE and SIZE raise the net steadily, HOUR does nothing beyond luck; few cells above 0 in 2022 and 2023 (dear years), more after; the link of the gain before cost from year to year positive, 0.1 to 0.3; good cells keep less than
half of their net the year after."""
import json
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; CACHE = Path.home() / "cells_cache"; T = HERE / "tables"; YEARS = list(range(2022, 2027)); N = 40; SIDE = {1: "buy", -1: "sell"}
def load():
    m, z, _ = pd.read_pickle(CACHE / "classes.pkl"); A = []
    for f in sorted((CACHE / "trades").glob("*.pkl")):
        x = pd.read_pickle(f)[0]
        if x is None or not len(x): continue
        s = "learning" if f.stem == "learning" else "bot 1h" if f.stem == "bot1h" else None; x["source"] = s or x.effect.str.split().str[0]; A.append(x)
    x = pd.concat(A, ignore_index=True); at = pd.MultiIndex.from_arrays([x.entry - pd.Timedelta("1h"), x.coin]); get = lambda q: q.ffill(limit=3).stack().reindex(at).to_numpy(); x["MOVE"], x["SIZE"] = get(m), get(z); x["HOUR"] = x.entry.dt.hour // 4; x["SIDE"] = x.way.map(SIDE); x["year"] = x.entry.dt.year; x["day"] = x.entry.dt.normalize()
    k = 1 / x.groupby("effect").traded.transform("sum"); k[x.source.eq("bot 1h")] = 1 / x[x.source.eq("bot 1h")].traded.sum(); cols = ["gain", "fund", "traded", "cost", *range(N)]; x["n_hours"] = x.hours * x.traded; x[cols] = x[cols].mul(k, axis=0).astype("f8"); x["w_hours"] = x.hours * x.traded; print(len(x), "trades,", x.effect.nunique(), "effects; without a class", int(x[["MOVE", "SIZE"]].isna().any(axis=1).sum())); return x
def cells(x, by):
    x = x.dropna(subset=[b for b in by if b in x]); g = x.groupby([*by, "year"]); s = g[["gain", "fund", "traded", "cost", "w_hours", *range(N)]].sum(); d = x.assign(net=x.gain - x.cost - x.fund).groupby([*by, "year", "day"])[["net", "traded", "gain"]].sum().reset_index(); d = d.merge(s[["traded"]].rename(columns={"traded": "whole"}).assign(rho=(s.gain - s.cost - s.fund) / s.traded, gro=s.gain / s.traded).reset_index(), on=[*by, "year"])
    d["e2"] = (d.net - d.rho * d.traded) ** 2; e = d.groupby([*by, "year"]).e2.sum() ** .5; o = pd.DataFrame({"trades": g.size(), "days": g.day.nunique(), "openings a day": x.drop_duplicates([*by, "entry", "coin"]).groupby([*by, "year"]).size() / x.groupby("year").day.nunique().reindex(s.index.get_level_values("year")).to_numpy(), "hours": s.w_hours / s.traded, "before cost": 1e4 * s.gain / s.traded, "cost": 1e4 * s.cost / s.traded, "net": 1e4 * (s.gain - s.cost - s.fund) / s.traded, "error": 1e4 * e / s.traded})
    Z = 1e4 * (s[list(range(N))].sub(s.cost + s.fund, axis=0)).div(s.traded, axis=0); o["t"] = o.net / o.error; ok = o.days >= 20; return o[ok], Z[ok], 1e4 * (s.cost + s.fund).div(s.traded)[ok]
def study(o, Z, K, by):
    good = o.t >= 2; ZT = Z.div(o.error, axis=0); a = {"cell-years": len(o), "good, by year: really": good.groupby("year").sum().to_dict(), "good, by year: dealt days, average": (ZT >= 2).groupby("year").sum().mean(axis=1).round(1).to_dict(), "good, all years: really, dealt average, dealt 95 of 100 under": [int(good.sum()), round(float((ZT >= 2).sum().mean()), 1), float((ZT >= 2).sum().quantile(.95))], "net above 0, of 100, by year": (100 * (o.net > 0).groupby("year").mean()).round().to_dict()}
    P = {}; W = o.net.unstack("year"); G = o["before cost"].unstack("year"); E = good.unstack("year").eq(True); D = [Z[k].unstack("year") for k in range(N)]; DE = [(ZT[k] >= 2).unstack("year").eq(True) for k in range(N)]
    for y in YEARS[:-1]:
        if y not in W or y + 1 not in W: continue
        q = W[[y, y + 1]].dropna().index; c = E.loc[q, y]; lk = lambda V: round(float(V.loc[q, y].corr(V.loc[q, y + 1], method="spearman")), 2); dn = [float(D[k].loc[q, y + 1][DE[k].loc[q, y]].mean()) for k in range(N)]; gl = [float((D[k].add(0)).loc[q, y].sub(K.unstack("year").loc[q, y] * -1).corr(D[k].loc[q, y + 1].sub(K.unstack("year").loc[q, y + 1] * -1), method="spearman")) for k in range(N)]
        P[f"{y} to {y + 1}"] = {"cells": len(q), "link of the net": lk(W), "link before cost": lk(G), "link before cost, dealt: 95 of 100 under": round(float(np.quantile(gl, .95)), 2), "good cells": int(c.sum()), "their net this year": round(float(W.loc[q, y][c].mean()), 1), "their net the year after": round(float(W.loc[q, y + 1][c].mean()), 1), "above 0 the year after, of 100": round(100 * float((W.loc[q, y + 1][c] > 0).mean())) if c.any() else None, "all cells the year after": round(float(W.loc[q, y + 1].mean()), 1), "same choice on dealt days, the year after": round(float(np.nanmean(dn)), 1)}
    a["from a year to the next"] = P; full = W.dropna(); a["cells above 0 in all 5 years: really, dealt average"] = [int((full > 0).all(axis=1).sum()), round(float(np.mean([(D[k].loc[full.index] > 0).all(axis=1).sum() for k in range(N)])), 1), len(full)]; a["which"] = {" ".join(map(str, i if isinstance(i, tuple) else (i,))): full.loc[i].round(1).tolist() for i in full.index[(full > 0).all(axis=1)]}; return a
if __name__ == "__main__":
    T.mkdir(exist_ok=True); x = load(); R = {}; x["all"] = "all"; one = []
    for b in ("all", "MOVE", "SIZE", "HOUR", "SIDE"): o, Z, K = cells(x, ["source", b]); o = o.reset_index().rename(columns={b: "class"}); o.insert(1, "by", b); one.append(o)
    one = pd.concat(one, ignore_index=True); one.round(3).to_csv(T / "one_way.csv", index=False)
    for n, by in (("two_way", ["source", "MOVE", "SIZE", "SIDE"]), ("full", ["source", "MOVE", "SIZE", "SIDE", "HOUR"])): o, Z, K = cells(x, by); o.reset_index().round(3).to_csv(T / f"{n}.csv{'.gz' if n == 'full' else ''}", index=False); R[n] = study(o, Z, K, by)
    x["one"] = "one"; b = x[x.source == "bot 1h"]
    for s in ("source",): h = pd.concat([o for o in [cells(b, ["source", "SIZE"])[0]]]).reset_index(); R["bot 1h by SIZE: net bps, by year"] = {int(y): g.set_index("SIZE").net.round(1).to_dict() for y, g in h.groupby("year")}
    d = b.assign(net=b.gain - b.cost - b.fund).dropna(subset=["SIZE"]).groupby(["SIZE", "day"]).net.sum().unstack("SIZE").reindex(pd.date_range("2022-01-01", "2026-08-31")).fillna(0); R["bot 1h by SIZE: Sharpe of the days of entry, 2022 to 2026-08, small to large"] = [round(float(d[c].mean() / d[c].std() * 365 ** .5), 2) for c in d]
    (T / "answers.json").write_text(json.dumps(R, indent=1, default=str) + "\n"); pd.set_option("display.width", 250); pd.set_option("display.max_rows", 400)
    p = one.assign(v=one.net.round(1).astype(str) + " ±" + one.error.round(1).astype(str)).pivot(index=["source", "by", "class"], columns="year", values="v"); print(p.to_string()); print(json.dumps({k: ({a: b for a, b in v.items() if a != "which"} if isinstance(v, dict) else v) for k, v in R.items()}, indent=1, default=str)); print("above 0 in all 5 years:", json.dumps(R["two_way"]["which"], indent=0))
