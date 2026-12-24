"""Dig 10c: does the bot lose by holding coins at a new 20-day low? Observation on days already read (asked by the study session, 2026-12-24); no rule, no weighting proposed.   VENV_PYTHON bot_low.py   -> bot_low.json, bot_low.md
THE BOT: the replay (bot_by_strategy, bot_positions), 25 coins, 2018-09 to 2026-08; `held` = position at the close before the day, `gross` the day's gain, costs 9.5 bps on what is traded. AT A LOW = the coin closed under every close of the 20 days before on one of the last 5 days, known at that close (as in plain.py and low.py).
1 share of its long dollars at a low. 2 gain a dollar held a day, net of costs, one vote a day (dollars add up inside a day; error from blocks of 20 days): whole, the average coin's part, the coin's own part (gross less the average coin); at a low, not at a low, and the DIFFERENCE THE SAME DAY (days with both). 3 the fall family apart (daily strategies named a bounce, calm/tables/hind_strategies.csv).
 B14 again: among coins that fell the last day by more than their usual day, those the fall family holds more (above its middle) less those it holds less, next day; then the same among those not at a low, and among those at a low.
4 THE SWAP, on the bot's net position by coin: each day the long dollars on coins at a low go to the coins it holds long that day and that are not at a low, in proportion (none: kept as they were). Same money. Gain a day of the account at the file's size, the trading it adds, net, by year. Its shorts the same way round: shorts on coins at a low KEPT, the shorts on the others moved onto them (a coin takes at most three times what it had).
 Shown beside the bot's own gain a day. LARGE = the swap adds a tenth of the bot's own gain or more, net, in 2022-26, by 2 errors, and is above 0 to 2021: then it is a question for the portfolio's rules. Else: one line.
EXPECTED: 15 to 20 % of long dollars at a low, more in the fall family (40 %). Own part there under the others' by 5 to 15 bps a dollar a day, less than low.py's 14: OUR 25 COINS WERE ALIVE IN 2026, every one came back from its lows, so buying lows is flattered here, and a loss seen all the same would be larger on the coins of the time. The family buys lows because the market comes back: the average coin's part should be larger there and hide it. The swap: +0.1 bps of the account a day before cost, eaten by its own trading. B14: the lows explain a part, not the whole.
CAN'T LEAK: known at the close before; gains are finished records. Cells: about 30 in 3 periods."""
import json; from pathlib import Path; import sys
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE)]; import fast
K = 9.5e-4; c = fast.panel("1d", observe=True)["close"]; r = c.pct_change(fill_method=None); LOW = (c < c.shift(1).rolling(20, min_periods=20).min()).rolling(5, min_periods=1).max().shift(1) == 1; RG = np.random.default_rng(0)
PER = {"2018-21": range(2018, 2022), "2022-24": (2022, 2023, 2024), "2025-26": (2025, 2026), "2022-26": range(2022, 2027), **{str(y): (y,) for y in range(2018, 2027)}}
def mean(num, den=None):
    den = pd.Series(1., num.index) if den is None else den; b = (num.index - pd.Timestamp("2018-01-01")).days // 20; a = np.c_[num.groupby(b).sum(), den.groupby(b).sum()]; u = a[:, 0].sum() / a[:, 1].sum(); s = a[RG.integers(0, len(a), (1000, len(a)))].sum(1); return 1e4 * float(u), 1e4 * float((s[:, 0] / s[:, 1]).std())
txt = lambda v, k=0: f"{v[0]:+.{k}f} ({v[1]:.{k}f})"; cut = lambda x, ys: x[x.index.year.isin(ys)]
d = pd.concat([pd.read_csv(HERE.parent / f"bot_by_strategy_{x}.csv.gz", parse_dates=["day"]) for x in ("to_2021", "from_2022")]); d["traded"] = d.traded.fillna(0); fam = pd.read_csv(HERE.parent / "calm/tables/hind_strategies.csv", index_col=0).family; d["fall"] = (d.bar == "1d") & d.strategy.map(fam).fillna("").str.startswith("bounce")
pos = pd.concat([pd.read_csv(HERE.parent / f"bot_positions_{x}.csv.gz", parse_dates=["day"]) for x in ("to_2021", "from_2022")]).groupby(["day", "coin"])[["held", "gross", "traded"]].sum(); n = pos.groupby("day").size(); H = pos.held.unstack().fillna(0); have = pos.held.unstack().notna(); R = r.reindex(index=H.index, columns=H.columns).fillna(0); av = R.where(have).mean(axis=1); L = LOW.reindex(index=H.index, columns=H.columns).fillna(False)
i = pd.MultiIndex.from_frame(d[["day", "coin"]]); d["low"] = L.stack().reindex(i).fillna(False).to_numpy(bool); d["av"] = d.day.map(av); O = {}
def side(x, s):
    x = x[x.held * s > 0].copy(); x["h"] = x.held.abs(); x["net"] = x.gross - x.traded * K; x["common"] = x.held * x.av; x["own"] = x.gross - x.common; o = {}
    for p, ys in PER.items():
        w = x[x.day.dt.year.isin(ys)]; q = {"at a low, % of the money": round(100 * float(w.h[w.low].sum() / w.h.sum()))}
        for t, z in (("low", w[w.low]), ("not", w[~w.low])): g = z.groupby("day")[["net", "common", "own", "h"]].sum(); q |= {f"{t}: {k}": txt(mean(g[k], g.h)) for k in ("net", "common", "own")}
        a, b = (z.groupby("day")[["own", "h"]].sum().pipe(lambda g: g.own / g.h) for z in (w[w.low], w[~w.low])); j = pd.concat([a, b], axis=1).dropna(); q["own, low less not, same day"] = txt(mean(j.iloc[:, 0] - j.iloc[:, 1])); o[p] = q
    return o
O["longs"], O["longs of the fall family"], O["shorts"] = side(d, 1), side(d[d.fall], 1), side(d, -1)
us = r.abs().rolling(30, min_periods=20).median().shift(1); fell = (r < -us).shift(1, fill_value=False).reindex(index=H.index, columns=H.columns).fillna(False) & have; ff = d[d.fall & (d.held > 0)].groupby(["day", "coin"]).held.sum().unstack().reindex(index=H.index, columns=H.columns).fillna(0); O["B14 again: coins fallen the day before, held more less held less by the fall family, next day, bps"] = {}
for nm, m in (("all", fell), ("not at a low", fell & ~L), ("at a low", fell & L)):
    f = ff.where(m); md = f.median(axis=1); hi = f.gt(md, axis=0); lo = f.le(md, axis=0) & m; q = (R.where(hi).mean(axis=1) - R.where(lo).mean(axis=1)).dropna(); O["B14 again: coins fallen the day before, held more less held less by the fall family, next day, bps"][nm] = {p: txt(mean(cut(q, ys))) for p, ys in PER.items() if p[4:5] == "-"}
def swap(s):
    P = (H * s).clip(lower=0); src, dst = (L, ~L) if s > 0 else (~L, L); give = P.where(src, 0); keep = P.where(dst, 0); room = keep.sum(axis=1); mv = give.sum(axis=1).where(room > 0, 0)
    if s < 0: mv = np.minimum(mv, 2 * room)
    share = (mv / give.sum(axis=1).replace(0, np.nan)).fillna(0); N = give.mul(1 - share, axis=0) + keep.mul(1 + (mv / room.replace(0, np.nan)).fillna(0), axis=0); D = s * (N - P); new = H + D; gain = (D * R).sum(axis=1) / n; tv = lambda q: q.diff().abs().fillna(0).sum(axis=1) / n; add = tv(new) - tv(H); own = (pos.gross - pos.traded * K).groupby("day").sum() / n; x = pd.DataFrame({"gain": gain, "cost": add * K, "net": gain - add * K, "bot": own, "moved": mv / n, "add": add})
    return {p: {"moved, % of the account": round(100 * float(cut(x.moved, ys).mean()), 2), "gain before, bps of the account a day": txt(mean(cut(x.gain, ys)), 3), "trading added, % of the account a day": round(100 * float(cut(x["add"], ys).mean()), 2), "NET": txt(mean(cut(x.net, ys)), 3), "the bot itself": txt(mean(cut(x.bot, ys)), 2)} for p, ys in PER.items()}, x
O["swap of the longs off the lows"], x = swap(1); O["swap of the shorts onto the lows"], _ = swap(-1); a, b, z = mean(cut(x.net, range(2022, 2027))), mean(cut(x.bot, range(2022, 2027))), mean(cut(x.net, range(2018, 2022))); O["LARGE"] = bool(a[0] >= b[0] / 10 and a[0] >= 2 * a[1] and z[0] > 0)
md = []
for k, v in O.items():
    if not isinstance(v, dict): md.append(f"\n{k}: {v}"); continue
    col = list(v); rows = list(v[col[0]]); md += [f"\n**{k}**", "| | " + " | ".join(col) + " |", "|" + "---|" * (len(col) + 1)] + [f"| {q} | " + " | ".join(str(v[p][q]) for p in col) + " |" for q in rows]
print("\n".join(md)); (HERE / "bot_low.md").write_text("\n".join(md) + "\n"); (HERE / "bot_low.json").write_text(json.dumps(O) + "\n")
