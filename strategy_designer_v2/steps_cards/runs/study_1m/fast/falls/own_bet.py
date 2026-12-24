"""Dig 7, falls: B19 as ITS OWN small bet of fixed size beside the bot.   VENV_PYTHON falls/own_bet.py fetch | read [live | x20]   -> falls/tables/own_bet*.csv
Asked by the study session, 24 December, 16:20 Paris. ALL THE DAYS READ HERE HAVE BEEN READ BEFORE (the fact was found on them): this can NOT be a pass. It asks if the bet is worth writing down for days to come.
WRITTEN BEFORE THE RESULT (what a fall gains on average was known: B19; the sum with the bot was not):
FALLS: two thirds of the coins under their line (calm/curve.py, the definition the checker rebuilt: agitated coin, down over 24 h by more than its usual day), first minute, none in the 24 h before: 105 since 2022, 64 in 2018-21.
BET: one hour after, the average coin (every live coin, equal parts), kept 24 hours. Two bets never overlap.
SIZE, ONE ONLY: 2 / 18.9 = 10.58 % of the account a fall: the worst day the checker found since 2022 (-18.9 %) then costs 2 %. Same size every fall, every year. In 2018-21 a worse day may exist: it is shown, the size does not move.
PRICE: Kraken Futures' mark one minute after each order from 2022-04, else Binance (perpetual minutes from 2022, spot before). COST: each coin's and year's own (19 bps in and out before 2022) x 1.07 (B30: in and out of those hours against ordinary, all moments but the crash hour), funding 2.4 bps. Beside: 10 October 2025 paid 13 % dearer (B30's empty book), whatever the minute.
ACCOUNT: the gain is split at midnight by the minutes and added to the bot's day (bot_daily). The first day of each 4-month window is missing in bot_daily (23 days): counted 0 for the bot, so no bet's day is lost (added after a first run stopped on it, no result seen). Error: weeks for bps a day; blocks of 28 days drawn again for the change of Sharpe.
SPLIT, an observation: at the buy, is the bot's fall family (32) already long, over a tenth of its usual side, or not?
NEW MONEY: coin by coin, the part of the bet on a coin the bot already holds long (up to what it holds) = doubled; that meets a short = cancels it; the rest = new. For the whole bot and for the family. And the link of the bet's gain with the bot's on the same days.
CONTROL: the same bet at as many hours drawn at random in the period, 200 times.
HOW MANY NEW FALLS: n = (2 x spread of a fall / its mean)^2: even odds of 2 errors if the mean stays; x (2.84 / 2)^2 for 8 chances in 10.
WORTH WRITING DOWN IF: Sharpe of the bot + bet +0.1 or more in both periods, not less in more than one year of each, AND 63 new falls or fewer (3 years) for even odds. EXPECTED: the first two yes, the third no (about 130 falls, 6 years).
SECOND READING of the same days (asked 16:25 Paris, AFTER the first result): the UNIT was wrong. The first laid 2 % of the account beside the bot at its natural size (14 bps an ordinary day); the account is not held at that size. Same bet, nothing else moved, the bot's days and positions multiplied: "live" = to the live bot's swing, 0.88 % a day over 2022 to 2026-08 (outlook/RUN.md); "x20" = 9.47, the 20 % worst fall (two_factors.json). The first tables stay. The study session's expectation, before: Sharpe +0.05 to +0.1, worst fall hardly changed.
Why this can't leak: the line, the state and the coins are known at the minute of the fall; bought later; the bot's positions are midnight's; nothing after 2026-08-31."""
import sys, json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
HERE = Path(__file__).resolve().parent; FA = HERE.parent; sys.path[:0] = [str(FA), str(FA / "calm"), str(HERE)]; import look1 as L, curve as C; from look5 import ratio
SIZE = 2 / 18.9; UP = 1.07; MK = Path.home() / "perp_1m/own_bet_mark.pkl"; T = HERE / "tables"; PER = {"2018-21": ("2018-09-02", "2021-12-31"), "2022-26": ("2022-01-02", "2026-08-30")}; M1 = pd.Timedelta("1min"); H1 = pd.Timedelta("1h")
def falls(g): e = pd.read_pickle(C.CA.with_suffix(".pkl"))[g]; return e[e.level == "two thirds"].reset_index(drop=True)
def fetch():
    import urllib.request, time
    a, c, P = C.minutes("2022-26"); assert not {"ICP", "CVX", "QNT", "MANA"} & set(c); J = [(int(x.i), k, d) for _, x in falls("2022-26").iterrows() if x.known >= pd.Timestamp("2022-04-01") for k in range(len(c)) if np.isfinite(P[x.i + 60, k]) for d in (60, 1500)]
    def one(j):
        i, k, d = j; s = int((a + (i + 1 + d) * M1).timestamp()); u = f"https://futures.kraken.com/api/charts/v1/mark/PF_{dict(BTC='XBT').get(c[k], c[k])}USD/1m?from={s}&to={s + 59}"
        for n in range(5):
            try: r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=30)).get("candles"); return float(r[0]["close"]) if r else np.nan
            except Exception as ex:
                if getattr(ex, "code", 0) == 404: return np.nan
                time.sleep(1 + 2 * n)
        return None
    with ThreadPoolExecutor(16) as ex: R = list(ex.map(one, J))
    pd.to_pickle(pd.DataFrame([(i, c[k], d, r) for (i, k, d), r in zip(J, R)], columns=["i", "coin", "at", "mark"]), MK); print(len(J), "asked,", sum(r is None for r in R), "failed,", sum(r is not None and np.isnan(r) for r in R), "without a mark")
def read():
    import clock
    how = sys.argv[2] if len(sys.argv) > 2 else ""; tag = f"_{how}" if how else ""
    K = L.cost(); F_ = set(clock.family()[0]); X = pd.concat([pd.read_csv(FA / f"bot_by_strategy_{k}.csv.gz", parse_dates=["day"]) for k in ("to_2021", "from_2022")]); n = X.groupby("day").coin.nunique(); pv = lambda x: 100 * x.pivot_table(index="day", columns="coin", values="held", aggfunc="sum").fillna(0).div(n, axis=0); bot, fam = pv(X), pv(X[X.strategy.isin(F_)]).reindex(pv(X).index).fillna(0); bd = 1e4 * pd.read_csv(FA / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; k_ = {"": 1., "live": 88 / bd["2022-01-01":"2026-08-31"].std(), "x20": 9.47}[how]; bd, bot, fam = bd * k_, bot * k_, fam * k_; print("the bot x", round(k_, 2)); mk = pd.read_pickle(MK).pivot_table(index=["i", "coin"], columns="at", values="mark"); sh = lambda x: x.mean() / x.std() * 365 ** .5; dd = lambda x: (lambda e: float((np.maximum.accumulate(np.maximum(e, 0)) - e).max()))(np.cumsum(x.to_numpy())); R, S, N, A = [], [], [], []; rng = np.random.default_rng(0)
    for p, (lo, hi) in PER.items():
        a, c, P = C.minutes(p); base = bd.reindex(pd.date_range(lo, hi)).fillna(0); O = []; add = pd.Series(0., pd.date_range(lo, pd.Timestamp(hi) + pd.Timedelta("2D"))); us = fam[lo:hi].sum(axis=1).abs().mean()
        def bet(i, y, marks=True):
            """net of each live coin's bet in %, and the part made by midnight"""
            live = np.flatnonzero(np.isfinite(P[i + 60]) & np.isfinite(P[i + 1500])); t = a + (i + 61) * M1; mid = i + 60 + int((t.normalize() + pd.Timedelta("1D") - t) / M1); p0 = P[i + 60, live].astype(float); g = P[i + 1500, live] / p0 - 1; first = P[mid, live] / p0 - 1; on = 0
            if marks and p == "2022-26":
                for z, k in enumerate(live):
                    if (i, c[k]) in mk.index and np.isfinite(mk.loc[(i, c[k])]).all(): v = mk.loc[(i, c[k])]; g_ = v[1500] / v[60] - 1; first[z] += g_ - g[z]; g[z] = g_; on += 1
            co = np.array([K.loc[c[k], y] if y >= 2022 and c[k] in K.index else 9.5 for k in live]) * 2 * UP; return t, live, 100 * np.nanmean(g), co.mean() / 100 + .024, 100 * np.nanmean(first), on
        for _, x in falls(p).iterrows():
            t, live, g, co, first, on = bet(int(x.i), x.known.year); D = t.normalize(); add[D] += SIZE * 100 * (first - co); add[D + pd.Timedelta("1D")] += SIZE * 100 * (g - first); b = 100 * SIZE / len(live); r = {"known": x.known, "coins": len(live), "marked": on, "gain %": g, "cost %": co, "net %": g - co, "account bps": SIZE * 100 * (g - co), "family long %": fam.loc[D].sum() if D in fam.index else np.nan, "bot long %": bot.loc[D].sum() if D in bot.index else np.nan, "bot bps": bd.reindex([D, D + pd.Timedelta("1D")]).sum()}
            for nm, B in (("bot", bot), ("family", fam)): h = np.array([B[c[k]].get(D, 0) if c[k] in B else 0 for k in live]); r[f"{nm} doubled"] = 100 * np.clip(h, 0, b).sum() / b / len(live); r[f"{nm} cancels"] = 100 * np.clip(-h, 0, b).sum() / b / len(live)
            O.append(r)
        O = pd.DataFrame(O).set_index("known"); O["years"] = p; add = add.reindex(base.index).fillna(0); w = base.index.to_period("W"); m28 = len(base) // 28; Bm, Am = base.to_numpy()[:m28 * 28].reshape(m28, 28), add.to_numpy()[:m28 * 28].reshape(m28, 28); bs = []
        for _ in range(2000): k = rng.integers(0, m28, m28); bs.append(sh(pd.Series((Bm[k] + Am[k]).ravel())) - sh(pd.Series(Bm[k].ravel())))
        rs = []; i0, i1 = int((base.index[2] - a) / M1), int((base.index[-4] - a) / M1)
        for _ in range(200):
            z = pd.Series(0., add.index)
            for i in rng.integers(i0, i1, len(O)):
                t, live, g, co, first, _o = bet(int(i), (a + int(i) * M1).year, False)
                if len(live): D = t.normalize(); z[D] += SIZE * 100 * (first - co); z[D + pd.Timedelta("1D")] += SIZE * 100 * (g - first)
            rs.append(sh(base + z) - sh(base))
        new = base + add; u, e = ratio(add, pd.Series(1., add.index), w); v = O["net %"]; yrs = len(base) / 365; cr = add.copy(); q = O.index[O.index.normalize() == "2025-10-10"]
        if len(q): cr[(q[0] + H1).normalize()] -= SIZE * 100 * 13
        less = sum(sh(new[new.index.year == y]) < sh(base[base.index.year == y]) - .005 for y in set(base.index.year))
        R.append({"years": p, "falls": len(O), "at Kraken's mark, coins of 100": round(100 * O.marked.sum() / O.coins.sum()), "net a fall, % of the bet": f"{v.mean():.2f} ({v.std() / len(v) ** .5:.2f})", "up": int((v > 0).sum()), "bot, bps a day": round(base.mean(), 2), "bot, usual day, bps": round(base.std(), 1), "bet, bps a day (errors)": f"{u:.2f} ({u / e:+.1f})", "Sharpe": f"{sh(base):.2f} > {sh(new):.2f}", "change, error, 5 to 95 of 100": f"{sh(new) - sh(base):+.2f}, {np.std(bs):.2f}, {np.quantile(bs, .05):+.2f} to {np.quantile(bs, .95):+.2f}", "worst fall, bps": f"{dd(base):.0f} > {dd(new):.0f}", "at the bot's worst fall, bps a day": f"{base.mean():.2f} > {new.mean() * dd(base) / dd(new):.2f}", "worst fall of the bet alone": round(dd(add)), "bet's worst day (one fall), bps": f"{O['account bps'].min():.0f} on {O['account bps'].idxmin():%Y-%m-%d}", "years less": less, "10 Oct 2025 bought 13 % dearer: Sharpe": f"{sh(base + cr):.2f}" if len(q) else "", "same bet at random hours, change: middle, 95th": f"{np.median(rs):+.2f}, {np.quantile(rs, .95):+.2f}", "random as good, of 100": round(100 * float(np.mean(np.array(rs) >= sh(new) - sh(base))), 1), "traded a day, % of the account": round(200 * SIZE * len(O) / yrs / 365, 2), "net a dollar traded, bps": round(100 * v.mean() / 2, 1), "falls a year": round(len(O) / yrs, 1), "without the 5 best, net %": round(np.sort(v)[:-5].mean(), 2), "new falls, even odds / 8 in 10": f"{(2 * v.std() / v.mean()) ** 2:.0f} / {(2.84 * v.std() / v.mean()) ** 2:.0f}", "gain's link with the bot, days of the bet": round(O["account bps"].corr(O["bot bps"]), 2), "bot doubled, cancels, new, of 100": f"{O['bot doubled'].mean():.0f}, {O['bot cancels'].mean():.0f}, {100 - (O['bot doubled'] + O['bot cancels']).mean():.0f}", "family doubled, cancels, new": f"{O['family doubled'].mean():.0f}, {O['family cancels'].mean():.0f}, {100 - (O['family doubled'] + O['family cancels']).mean():.0f}"})
        for y in sorted(set(base.index.year)): b_, n_ = base[base.index.year == y], new[new.index.year == y]; o = O[O.index.year == y]; Y = {"year": y, "falls": len(o), "net a fall, %": round(o["net %"].mean(), 2), "bot, bps a day": round(b_.mean(), 2), "bet": round(add[add.index.year == y].mean(), 2), "Sharpe": f"{sh(b_):.2f} > {sh(n_):.2f}", "worst fall, bps": f"{dd(b_):.0f} > {dd(n_):.0f}"}; S.append(Y)
        lg = O["family long %"] > us / 10
        for nm, o in (("already long", O[lg]), ("not long", O[~lg])): z = o["net %"]; N.append({"years": p, "the fall family is": nm, "falls": len(o), "net a fall, % (error)": f"{z.mean():.2f} ({z.std() / len(z) ** .5:.2f})", "up": int((z > 0).sum()), "bps of account a day": round(o["account bps"].sum() / len(base), 2), "worst, bps": round(o["account bps"].min()), "bot's side then, %": round(o["bot long %"].mean(), 1), "bot's gain those 2 days, bps": round(o["bot bps"].mean(), 1), "bot doubled, of 100": round(o["bot doubled"].mean()), "by year": " ".join(f"{y}: {q_['net %'].mean():.2f} ({len(q_)})" for y, q_ in o.groupby(o.index.year))})
        A.append(O)
    A = pd.concat(A); A.round(3).to_csv(T / f"own_bet_falls{tag}.csv"); v = A["net %"]
    for nm, z in (("own_bet", R), ("own_bet_years", S), ("own_bet_split", N)): z = pd.DataFrame(z); z.to_csv(T / f"{nm}{tag}.csv", index=False); print((z.T if nm == "own_bet" else z).to_string())
    print("worst five", A["account bps"].nsmallest(5).round(0).to_dict()); print("all years: new falls, even odds / 8 in 10", round((2 * v.std() / v.mean()) ** 2), round((2.84 * v.std() / v.mean()) ** 2))
if __name__ == "__main__": pd.set_option("display.width", 260); pd.set_option("display.max_columns", 30); pd.set_option("display.max_colwidth", 120); {"fetch": fetch, "read": read}[sys.argv[1]]()
