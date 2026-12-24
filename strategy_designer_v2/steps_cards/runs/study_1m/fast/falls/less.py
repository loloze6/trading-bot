"""Dig 7, falls, 2b: the use for the bot: hold LESS after the quiet shared falls, where all 8 worst cases since 2022 are.   VENV_PYTHON falls/less.py   -> falls/tables/less*.csv
Written before looking. The split (quiet or shaken) was found on these years: this measures what it would have been worth to the bot, it proves nothing.
FALLS: design list. QUIET = agitation at the moment not above the middle one of all earlier moments (20 needed; known then). STRAIGHT = |average coin's 24 h| over the sum of its hourly |moves|, above the middle one of earlier moments. SHAKEN = the others, as control: holding less there must cost.
WHAT IS DONE: from the first midnight after the moment (the bot's own hour), for 1 or 3 days, the part named is held at half or not at all; then as before. PARTS: the whole bot; its longs only (coins where it is net long); its fall family.
MONEY: bot_by_strategy, % of the account; the day's own gain (inside the day too) scaled; cost at the true price of the coin and year (9.5 bps before 2022), on the change of position by coin, less than what the bot would have traded counted as saved; funding of longs 2.37 bps a day.
SHOWN first: the bot after quiet falls, day 1, 2, 3 after the midnight; its 10 worst days and whether one of these three days follows a quiet, a shaken or no fall; 2022-11-09.
Then for each way: change in bps of the account a day (errors, weeks), Sharpe, worst fall (points of the account), the size it would allow at the bot's own worst fall and the gain a day at that size, by year.
COUNTED: 3 kinds of falls x 3 parts x 2 sizes x 2 lengths = 36 ways a period; the one read first: QUIET, whole bot, half, 3 days. LUCK for it: the same on as many midnights drawn at random (300 times).
WORTH freezing only if in both periods Sharpe rises by 0.05 or more, the worst fall shrinks, and shaken falls do the reverse. Expected: little given up (2 bps a moment), worst fall a tenth smaller since 2022, nothing to 2021."""
import warnings; warnings.filterwarnings("ignore")
import sys, json, numpy as np, pandas as pd, moments as M
from pathlib import Path
from why import save, HERE, T, H1
FA = HERE.parent; sys.path[:0] = [str(FA), str(FA / "calm")]; import look1 as L; from look5 import ratio
D1 = pd.Timedelta("1D"); ER = {"2018-21": ("2018-09-03", "2021-12-31"), "2022-26": ("2022-01-02", "2026-08-31")}
X = pd.concat([pd.read_csv(FA / f"bot_by_strategy_{k}.csv.gz", parse_dates=["day"]) for k in ("to_2021", "from_2022")]); n = X.groupby("day").coin.nunique(); days = pd.date_range("2018-09-02", "2026-08-31"); cs = sorted(X.coin.unique()); fam = pd.read_csv(FA / "calm/tables/hind_strategies.csv", index_col=0).family; X["f"] = X.strategy.map(fam).fillna("").str.startswith("bounce"); X["h"], X["g"], X["t"] = (X[c] / X.day.map(n) for c in ("held", "gross", "traded")); pv = lambda z, c: z.pivot_table(index="day", columns="coin", values=c, aggfunc="sum").reindex(index=days, columns=cs).fillna(0).to_numpy()
H, G, TR, HF, GF = pv(X, "h"), pv(X, "g"), pv(X, "t"), pv(X[X.f], "h"), pv(X[X.f], "g"); K = L.cost(); C = np.array([[K.loc[c, y] if y >= 2022 and c in K.index else 9.5 for c in cs] for y in days.year]) * 1e-4; bot = 1e4 * pd.read_csv(FA / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0].reindex(days).fillna(0)
own = pd.Series(1e4 * (G.sum(1) - (TR * 9.5e-4 * .82).sum(1) - np.clip(H, 0, None).sum(1) * .000237), days); print("check, days here against bot_daily: link", round(own.corr(bot), 4), "mean", round(own.mean(), 3), round(bot.mean(), 3))
P = M.prices(); P.index = P.index + H1; av = np.log1p(P.pct_change(fill_method=None).mean(axis=1)); st = av.rolling(24).sum().abs() / av.abs().rolling(24).sum(); Km = pd.read_csv(HERE / "moments.csv", parse_dates=["known at"]).query("list == 'design'").set_index("known at"); Km["st"] = st.reindex(Km.index); cut, cs_ = Km.agitation.expanding(20).median().shift(1), Km.st.expanding(20).median().shift(1); ok = cut.notna(); KD = {"quiet": Km.index[ok & (Km.agitation <= cut)], "quiet and straight": Km.index[ok & (Km.agitation <= cut) & (Km.st > cs_)], "shaken": Km.index[ok & (Km.agitation > cut)]}
mid = lambda ts: [int((t.normalize() + (D1 if t.hour or t.minute else 0 * D1) - days[0]).days) for t in ts]
def way(ix, part, f, L_):
    s = np.ones(len(days)); [s.__setitem__(slice(max(i, 0), max(i, 0) + L_), f) for i in ix if i >= 0]; s = s[:, None]
    if part == "whole bot": H2, G2 = H * s, G * s
    elif part == "its longs": k = np.where(H > 0, s, 1); H2, G2 = H * k, G * k
    else: H2, G2 = H - HF * (1 - s), G - GF * (1 - s)
    d = lambda h: np.abs(np.diff(h, axis=0, prepend=h[:1])); return pd.Series(1e4 * ((G2 - G).sum(1) - ((d(H2) - d(H)) * C).sum(1) - (np.clip(H2, 0, None) - np.clip(H, 0, None)).sum(1) * .000237), days)
sh = lambda x: x.mean() / x.std() * 365 ** .5; dd = lambda x: (lambda e: float((np.maximum.accumulate(np.maximum(e, 0)) - e).max()))(np.cumsum(np.asarray(x)))
if __name__ == "__main__":
    pd.set_option("display.width", 280); pd.set_option("display.max_columns", 40); R = []
    for p, (a, b) in ER.items():
        for k, ts in KD.items():
            i = [j for j in mid(ts) if pd.Timestamp(a) <= days[0] + j * D1 <= pd.Timestamp(b) - 3 * D1]; r = {"years": p, "falls": k, "number": len(i), "net side, %": round(100 * H[i].sum(1).mean(), 2)}
            for q in range(3): v = bot.iloc[[j + q for j in i]]; r[f"day {q + 1}: bps (errors); worst"] = f"{v.mean():+.1f} ({v.mean() / (v.std() / len(v) ** .5):+.1f}); {v.min():.0f}"
            r["ordinary day"] = round(bot[a:b].mean(), 1); R.append(r)
    save(R, "less_after"); w = {}
    for k in ("quiet", "shaken"): [w.setdefault(j + q, f"{k}, day {q + 1}, {days[0] + j * D1:%Y-%m-%d}") for j in mid(KD[k]) for q in range(3)]
    print("\nworst days"); R = [{"day": str(d.date()), "bps": round(v), "net side before, %": round(100 * H[(d - days[0]).days].sum(), 1), "after which fall": w.get((d - days[0]).days, "none")} for p, (a, b) in ER.items() for d, v in bot[a:b].nsmallest(10).items()]; save(R, "less_worst_days"); R = []; rng = np.random.default_rng(0)
    for p, (a, b) in ER.items():
        B = bot[a:b]; yrs = sorted(set(B.index.year))
        for k, ts in KD.items():
            for part in ("whole bot", "its longs", "its fall family"):
                for f in (.5, 0):
                    for l in (1, 3):
                        x = way(mid(ts), part, f, l)[a:b]; N = B + x; u, e = ratio(x, pd.Series(1., x.index), x.index.to_period("W")); R.append({"years": p, "falls": k, "part": part, "held": "half" if f else "none", "days": l, "bps a day (errors)": f"{u:+.3f} ({u / e:+.1f})", "Sharpe": f"{sh(B):.2f} > {sh(N):.2f}", "dS": sh(N) - sh(B), "worst fall, bps": f"{dd(B):.0f} > {dd(N):.0f}", "size allowed": round(dd(B) / dd(N), 2), "gain a day at the same worst fall": f"{B.mean():.2f} > {N.mean() * dd(B) / dd(N):.2f}", "worst day": f"{B.min():.0f} > {N.min():.0f}", **{str(y): round(sh(N[N.index.year == y]) - sh(B[B.index.year == y]), 2) for y in yrs}})
        ts = mid(KD["quiet"]); m = sum(1 for j in ts if pd.Timestamp(a) <= days[0] + j * D1 <= pd.Timestamp(b)); lo, hi = (pd.Timestamp(a) - days[0]).days, (pd.Timestamp(b) - days[0]).days - 4; z = [B + way(list(rng.integers(lo, hi, m)), "whole bot", .5, 3)[a:b] for _ in range(300)]; ds = [sh(q) - sh(B) for q in z]; wd = [dd(q) / dd(B) for q in z]; print(p, "random midnights, half the bot 3 days: change of Sharpe middle, 95th", np.round(np.quantile(ds, [.5, .95]), 3), "| worst fall kept, middle, 5th of 100", np.round(np.quantile(wd, [.5, .05]), 2))
    O = pd.DataFrame(R); O.round(3).to_csv(T / "less.csv", index=False); print(O[(O.days == 3) | (O.part == "whole bot")].drop(columns="dS").to_string(index=False))
