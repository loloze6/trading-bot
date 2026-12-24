"""F4 and F6 of the facts register, rebuilt: many coins soar only in months when bitcoin rises over 5 % (11 of 11), and the bot earns 70 % of its money in those 11 months of 56.
  CACHE=DIR VENV_PYTHON fact_season.py    -> fact_season.json      (needs moving_lists.py, facts_fetch.py every, rebuild_traded.py)
SEASON: a month in which one in ten or more of the 60 most traded perpetuals (90 days before, listed 90 days, dead ones in, bitcoin aside) gains 50 % or more. Bot: the replay from 2022 (own account, rebuild_traded.py), size 1.
Asked before the result: (1) windows of 30 days begun on ANY day, not only the 1st (all 30 ways to cut the calendar; every start): are seasons still only in bitcoin's rises, and what does the bot earn in them;
(2) the same thing twice? seasons named only by coins that are NOT the bot's; what anything long earns there (the average of our 25 held at one size); how much of the bot's month is left once the average coin's and bitcoin's months are taken out,
in seasons and out; the months of the same rise of our average coin that were no season; (3) the bar: 5, 6, 7.5, 10, 15, 20 of 100 coins; 30, 40, 50, 75 % of gain; bitcoin 0, 3, 5, 10 %;
(4) chance: the share the bot would make in 11 months drawn at random, and in its own 11 best.
F4 HOLDS if on any 30 days 9 seasons of 10 fall in bitcoin's rises over 5 %; F6 is "the same thing twice" for the part the average coin's month explains.
Why this can't leak: lists use the days before; the rest describes months that are over, to 2026-08-31."""
import json, os, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
from moving_fetch import OURS
from my_judge import COINS, DATA
from fact_middle import OUT, base
C = Path(os.environ["CACHE"]); D1 = pd.Timedelta("1D"); X = {}
for f in (C / "perp1d").glob("*USDT.pkl"):
    x = pd.read_pickle(f)
    if len(x) and base(f.stem) not in OUT: X[f.stem] = [x[["close", "dollars"]]]
for f in (C / "fd").glob("*_2025-01.pkl"):
    x = pd.read_pickle(f); p = f.stem[:-8]
    if x is not None and base(p) not in OUT: X.setdefault(p, []).append(x[["close", "dollars"]])
X = {p: (lambda z: z[~z.index.duplicated()].sort_index())(pd.concat(v)) for p, v in X.items()}; X = {p: x[:x.index[x.dollars > 0][-1]] for p, x in X.items() if (x.dollars > 0).any()}
DAYS = pd.date_range("2021-06-01", "2026-08-31"); PC = pd.DataFrame({p: x.close.reindex(DAYS) for p, x in X.items()}); PV = pd.DataFrame({p: x.dollars.reindex(DAYS).fillna(0) for p, x in X.items()}); FIRST = pd.Series({p: x.index[0] for p, x in X.items()}); CV = PV.cumsum(); FF = PC.ffill(); B = PC["BTCUSDT"]; ours = {c + "USDT" for c in OURS}
bot = pd.read_csv(C / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]["2022":"2026-08-31"].reindex(pd.date_range("2022-01-01", "2026-08-31")).fillna(0)
px = {}
for c in COINS: d = pd.read_csv(DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"]); s = pd.Series(d.close.to_numpy(), pd.to_datetime(d.timestamp.str[:10])); px[c] = s[~s.index.duplicated()][90:]
AV = pd.DataFrame(px).asfreq("D").pct_change(fill_method=None).mean(axis=1).reindex(bot.index).fillna(0)
def window(s, e, n=60):
    y = s - D1; v = (CV.loc[y] - CV.loc[y - 90 * D1]); ok = PC.loc[y].notna() & (FIRST.reindex(v.index) <= s - 90 * D1); L = [p for p in v[ok].sort_values(ascending=False).index if p != "BTCUSDT"][:n]; g = FF.loc[e, L] / FF.loc[y, L] - 1; o = np.array([p in ours for p in L]); return {"s": s, "e": e, "g": g.to_numpy(), "ours": o, "btc": B[e] / B[y] - 1, "bot": float(bot[s:e].sum()), "avg": float(np.log1p(AV[s:e]).sum())}
def soar(w, gain=.5, only=None): g = w["g"] if only is None else w["g"][w["ours"] == only]; return float((g >= gain).mean())
def table(W, share=.1, gain=.5, btc=.05, only=None):
    s = np.array([soar(w, gain, only) >= share for w in W]); b = np.array([w["btc"] > btc for w in W]); e = np.array([w["bot"] for w in W]); return {"windows": len(W), "seasons": int(s.sum()), "of them bitcoin over": int((s & b).sum()), "bitcoin over, windows": int(b.sum()), "bot's gain in seasons, of 100": round(100 * float(e[s].sum() / e.sum())) if s.any() else None, "bot a window in seasons, others, %": [round(100 * float(e[k].mean()), 2) if k.any() else None for k in (s, ~s)]}
if __name__ == "__main__":
    out = {}; W = [window(m, m + pd.offsets.MonthEnd(0)) for m in pd.date_range("2022-01-01", "2026-08-01", freq="MS")]; out["calendar months"] = table(W); s = np.array([soar(w) >= .1 for w in W]); e = np.array([w["bot"] for w in W]); a = np.array([w["avg"] for w in W]); bt = np.array([w["btc"] for w in W]); out["the seasons"] = [str(w["s"])[:7] for w, k in zip(W, s) if k]
    cuts = [[window(q, q + 29 * D1) for q in pd.date_range(pd.Timestamp("2022-01-01") + o * D1, "2026-08-02", freq="30D")] for o in range(30)]; T = [table(c) for c in cuts]; f = lambda k: [int(np.min(k)), round(float(np.median(k)), 1), int(np.max(k))]; out["30 ways to cut the days in 30s: seasons; share of them with bitcoin over 5 %, of 100; bot's gain in seasons, of 100 (least, middle, most)"] = [f([t["seasons"] for t in T]), f([100 * t["of them bitcoin over"] / t["seasons"] for t in T]), f([t["bot's gain in seasons, of 100"] for t in T])]
    al = [w for c in cuts for w in c]; out["every start day together"] = table(al); no = [w for w in al if soar(w) >= .1 and w["btc"] <= .05]; out["seasons without bitcoin over 5 %: starts, bitcoin's gain, share that soars"] = [[str(w["s"])[:10], round(100 * w["btc"], 1), round(100 * soar(w))] for w in sorted(no, key=lambda w: w["s"])][::max(1, len(no) // 15)]; out["share of windows with bitcoin over 5 % that are a season, of 100"] = round(100 * float(np.mean([soar(w) >= .1 for w in al if w["btc"] > .05])))
    out["seasons named only by coins that are not ours; only by ours"] = [table(W, only=False), table(W, only=True)]; out["a plain hold of our 25: share of its (log) gain; a month in seasons, others, %"] = [round(100 * float(a[s].sum()), 1), round(100 * float(a.sum()), 1), [round(100 * float(a[k].mean()), 1) for k in (s, ~s)]]
    fit = lambda Z, y: Z @ np.linalg.lstsq(Z, y, rcond=None)[0]; one = np.ones(len(e)); lines = {}
    for n, Z in (("the average coin's month", np.c_[one, a]), ("its rise and its fall apart", np.c_[one, np.maximum(a, 0), np.minimum(a, 0)]), ("and bitcoin's", np.c_[one, np.maximum(a, 0), np.minimum(a, 0), bt])):
        h = fit(Z, e); r = e - h; er = lambda k: r[k].std(ddof=1) / k.sum() ** .5; lines[n] = {"of the swing of the bot's months, of 100": round(100 * float(1 - r.var() / e.var())), "extra in seasons less others, seen, %": round(100 * float(e[s].mean() - e[~s].mean()), 2), "of it explained": round(100 * float(h[s].mean() - h[~s].mean()), 2), "left, errors": [round(100 * float(r[s].mean() - r[~s].mean()), 2), round(float((r[s].mean() - r[~s].mean()) / (er(s) ** 2 + er(~s) ** 2) ** .5), 1)]}
    out["how much of the bot's extra in seasons is the coins' own month"] = lines; lo = a[s].min(); alike = ~s & (a >= np.quantile(a[s], .1)); out["months whose rise of our average coin was as large (its lowest tenth in seasons or more) but no season: number, bot %, average coin %; the seasons"] = [int(alike.sum()), round(100 * float(e[alike].mean()), 2), round(100 * float(a[alike].mean()), 1), [int(s.sum()), round(100 * float(e[s].mean()), 2), round(100 * float(a[s].mean()), 1)]]
    k = np.sort(e)[::-1]; o_ = np.argsort(a)[::-1][:s.sum()]; ob = np.argsort(bt)[::-1][:s.sum()]; rng = np.random.default_rng(0); R = [e[rng.choice(len(e), s.sum(), replace=False)].sum() / e.sum() for _ in range(5000)]; out["share of the bot's gain, of 100: 11 seasons; its own 11 best months; the 11 best of our average coin; of bitcoin; 11 at random (95th)"] = [round(100 * float(x)) for x in (e[s].sum() / e.sum(), k[:s.sum()].sum() / e.sum(), e[o_].sum() / e.sum(), e[ob].sum() / e.sum(), np.median(R))] + [round(100 * float(np.quantile(R, .95)))]
    out["by year: seasons; bot in seasons, in others, % sum"] = {int(y): [int(s[[w["s"].year == y for w in W]].sum()), *[round(100 * float(e[np.array([w["s"].year == y for w in W]) & k].sum()), 1) for k in (s, ~s)]] for y in range(2022, 2027)}
    out["the bar moved: seasons, with bitcoin over 5 %, bot's share"] = {f"{int(1000 * x) / 10} of 100 coins gain {int(100 * z)} %": [t["seasons"], t["of them bitcoin over"], t["bot's gain in seasons, of 100"]] for x in (.05, .06, .075, .1, .15, .2) for z in (.3, .4, .5, .75) for t in [table(W, x, z)]}; out["bitcoin over 0, 3, 5, 10 %: seasons in it of 11, such months"] = [[t["of them bitcoin over"], t["bitcoin over, windows"]] for x in (0, .03, .05, .1) for t in [table(W, btc=x)]]
    print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
