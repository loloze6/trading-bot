"""Direction 12, step 3: is 2025-26 a weak year like 2018 and 2022, or another kind? And how likely is it by luck?   VENV_PYTHON weak.py   -> tables/weak.json
Written before its figures (asked by the study session). Known: causes.py's yardsticks by year; the bot 8.7, 3.8 and 1.6 points in 2018, 2022, 2025-26.
1. SAME KIND? Each yardstick in 2018, 2022, 2025, 2026: market of the old and of the later coins; swing; how alike the coins move; trend; day after day; hour after hour; how long rises last (average length, in days, of stretches where the 25 coins' index is over its
   20-day average; and what the market did in the 10 days after it crossed over it); the bot in rising and in falling months; the bot's rest beyond the market line (causes.py's, fitted to 2021). UNLIKE = 2025 AND 2026 both outside the range of 2018 and 2022, and also
   outside every other year from 2018: said "never seen since 2018"; else "seen before". Many yardsticks are read (about 14): one or two outside by luck is expected.
2. LUCK: the book's days 2018-24, their average moved so that the Sharpe is 2.0; 608 days (2025-01 to 2026-08) drawn 20,000 times in blocks of 30 and of 90 days: how often is the Sharpe 0.22 or less? Also: the same if the true Sharpe is what the market line leaves for
   2025-26 (its points on its swing). And every stretch of 608 days really seen in 2018-24: the lowest.
3. THE SIGNALS: the three rising-market strategies (001-01, 018-05, 031-01.g1.g1.g2.g1.d1) and the 12 others: share of coin-days held, entries a year for each coin, and what the held coins did against what all coins did those days. MET LESS = held time down by a third;
   MET AND FAILED = held time kept, gain a day held gone.
4. THE LATER COINS: by dollars traded on Kraken spot in the 90 days before (upper and lower half of the coins open that day), old and later apart: before costs a dollar by period.
EXPECTED: 1: the same kind of market as 2022 but milder, so the bot should have done better: unlike by its rest; 2: 1 to 3 in 100; 3: met and failed; 4: small later coins worst."""
import json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import data, fast
from by_strategy import COST, PER, T, book_days
from causes import bl
from data import cn
w, K = data.rows("v8"); X = data.days("v8"); X["net"] = X.gross - X.turn * COST - X.fund; D = book_days(data.days("v8"), w); al = pd.date_range("2016-01-02", "2026-08-31"); B = sum(D.loc[k].net.reindex(al).fillna(0) * v for k, v in w.items()); R = {}
f = pd.DataFrame({c: pd.read_csv(fast.cs.LOCAL / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"], index_col=0, parse_dates=True).close for c in cn.common_record_coins()}); V = pd.DataFrame({c: pd.read_csv(fast.cs.LOCAL / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "volume"], index_col=0, parse_dates=True).volume for c in cn.common_record_coins()})
def tidy(z): z.index = pd.to_datetime(z.index).tz_localize(None).normalize(); return z[~z.index.duplicated()].asfreq("D")["2015":"2026-08-31"]
C, V = tidy(f), tidy(V); C = C.where(C.notna().cumsum() > 90); r = C.pct_change(fill_method=None).clip(-.9, 3); m = r.mean(axis=1).fillna(0); first = X.groupby("coin").day.min(); old = [c for c in first.index if first[c] <= pd.Timestamp("2018-05-01")]; new = [c for c in first.index if c not in old]
I = (1 + m).cumprod(); over = I > I.rolling(20).mean(); st = (over != over.shift()).cumsum(); ln = over.groupby(st).transform("size"); cross = over & ~over.shift(1, fill_value=False); after = I.shift(-10) / I - 1; J = json.loads((T / "causes_market.json").read_text())["by year"]
mo = pd.DataFrame({"b": B, "m": m.reindex(al)}); p20 = np.sign(C / C.shift(20) - 1).shift(1); mo["t"] = ((p20 * r).mean(axis=1) - p20.diff().abs().mean(axis=1) * COST - p20.clip(lower=0).mean(axis=1) * .000237).reindex(al); mo = mo.resample("ME").sum(); g = lambda z: np.column_stack([np.ones(len(z)), z.m.clip(lower=0), z.m.clip(upper=0), z.t]); a = mo[:"2021"]; b, *_ = np.linalg.lstsq(g(a), a.b, rcond=None); mo["said"] = g(mo) @ b; mo["rest"] = mo.b - mo.said
def one(y):
    s = str(y); z = mo.loc[s]; j = J[s]; pr = lambda cs: round(100 * float((1 + r.loc[s, cs].mean(axis=1)).prod() - 1)); u = over.loc[s]; return {"old coins %": pr(old), "later coins %": pr(new) if y >= 2018 else None, "coins' daily swing %": j["a coin's daily swing %"], "how alike": j["how alike coins move"], "always long, sharpe": j["always long, sharpe"], "trend 5 d": j["trend 5 d, sharpe"], "trend 20 d": j["trend 20 d, sharpe"], "trend 60 d": j["trend 60 d, sharpe"], "day after day, bps": j["day after day, bps a day"], "hour after hour, bps": j["hour after hour, bps a day"],
      "days of a rise, average": round(float(ln[u.index][u & (u != u.shift())].mean()), 1), "10 days after a rise starts, %": round(100 * float(after.loc[s][cross.loc[s]].mean()), 1), "days over the average, of 100": round(100 * float(u.mean())), "bot: a rising month": round(100 * float(z.b[z.m > 0].mean()), 2), "bot: a falling month": round(100 * float(z.b[z.m <= 0].mean()), 2), "bot: rest beyond the line, points": round(1200 * float(z.rest.mean()), 1)}
Y = pd.DataFrame({y: one(y) for y in range(2018, 2027)}); R["1. by year"] = Y.to_dict(); print(Y.to_string()); U = {}
for n, q in Y.iterrows():
    q = q.astype(float); l, wk, ot = q[[2025, 2026]], q[[2018, 2022]], q[[y for y in range(2018, 2025)]]; side = "under" if (l < wk.min()).all() else "over" if (l > wk.max()).all() else None
    if side: U[n] = side + (" every year since 2018" if ((l < ot.min()).all() if side == "under" else (l > ot.max()).all()) else " 2018 and 2022, seen in other years")
R["1. unlike 2018 and 2022"] = U
rng = np.random.default_rng(0); d = B["2018":"2024"].to_numpy(); late = B["2025":].to_numpy(); N = len(late); S = lambda z: z.mean(-1) / z.std(-1) * 365 ** .5; came = float(S(late)); R["2. days, sharpe that came"] = [N, round(came, 2)]
line = 12 * float(mo["2025":].said.mean()) / (late.std() * 365 ** .5); R["2. sharpe the market line leaves for 2025-26 (its points on the swing that came)"] = round(line, 2)
for true in (2.0, line):
    x = d - d.mean() + true * d.std() / 365 ** .5; q = {}
    for k in (30, 90): i = rng.integers(0, len(x) - k + 1, (20000, N // k + 1)); z = np.concatenate([x[i[:, j][:, None] + np.arange(k)] for j in range(i.shape[1])], 1)[:, :N]; q[f"blocks of {k} days"] = f"{100 * float((S(z) <= came).mean()):.2f} of 100"
    R[f"2. chance of {came:.2f} or less if the true sharpe is {true:.2f}"] = q
ro = np.array([S(d[i:i + N]) for i in range(len(d) - N)]); R["2. every stretch of 608 days seen in 2018-24: lowest, middle sharpe"] = [round(float(ro.min()), 2), round(float(np.median(ro)), 2)]
X["per"] = X.day.dt.year.map(bl); X["r"] = r.stack().reindex(pd.MultiIndex.from_arrays([X.day, X.coin])).to_numpy(); three = [k for k in w if data.tag(K[k]).split()[0] in ("001-01", "018-05", "031-01.g1.g1.g2.g1.d1")]
for lab, ks in {"3 rising-market": three, "12 others": [k for k in w if k not in three]}.items():
    for n in PER:
        z = X[X.key.isin(ks) & (X.per == n)]; h = z[z.prev_pos != 0]; prev = z.groupby(["key", "coin"]).prev_pos.shift(); ent = int(((z.prev_pos != 0) & (prev == 0)).sum()); sd = np.sign(h.prev_pos); R[f"3. {lab}, {n}"] = {"held, of 100 coin-days": round(100 * len(h) / len(z), 1), "entries a year for a coin": round(ent / len(z) * 365, 1), "a day held: the coin's move the way held, bps": round(1e4 * float((sd * h.r).mean()), 1), "all coins, all days, bps": round(1e4 * float(z.r.mean()), 1)}
DV = (C * V).rolling(90, min_periods=45).mean().shift(1); half = DV.rank(axis=1, pct=True) > .5; X["big"] = half.stack().reindex(pd.MultiIndex.from_arrays([X.day, X.coin])).to_numpy(); X["w"] = X.key.map(w)
for lab, cs in {"old": old, "later": new}.items():
    for bg, bn in ((True, "more traded half"), (False, "less traded half")): R[f"4. {lab}, {bn}: before costs a dollar, bps (dollars, of 100 of the period)"] = {n: [round(1e4 * float((z.gross * z.w).sum() / (z.turn * z.w).sum()), 1), round(100 * float((z.turn * z.w).sum() / (X[X.per == n].turn * X[X.per == n].w).sum()))] for n, z in X[X.coin.isin(cs) & (X.big == bg)].groupby("per")}
for k, v in R.items():
    if k != "1. by year": print(k, "|", v)
(T / "weak.json").write_text(json.dumps(R, indent=1, default=str) + "\n")
