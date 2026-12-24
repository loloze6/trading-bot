"""Dig 6, second part: two things seen in table.md, attacked where they were NOT seen.   VENV_PYTHON outside/night.py fetch | read -> outside/night.json, outside/night.md
Written after table.md, before any of this was computed (2026-12-24).
SEEN 1, THE NIGHT TURNED BACK: SPY's move from its close to its next open, the coins' own move over the same night taken out, is followed in the session (09:30 to 16:00 New York) by the coins' move the OTHER way, all five years: -0.15, -0.12, -0.11, -0.13, -0.11 (1.3 to 2.2 errors each). One of 293 cells, but of the few with one sign in the hard years.
SEEN 2, THE HOUR AFTER THE CLOSE: 17:00 to 18:00 New York on weekdays made +6, -7, +33, +30, +11 % a year in 2 % of the time.
NOW, as one could have it: s = SPY's jump less (ratio x the coins' night), the ratio learned on the 250 nights before; over its own spread of the 60 nights before; known at 09:30. The coins are bought at 10:00, half an hour later, and held to 16:00 (session) or to the next open of SPY + 30 minutes (day). `bare` = the jump alone, nothing taken out. Night before = weekday nights and week-ends alike.
WHERE: (a) OLD YEARS, 2018 to 2021, SPY and our coins then listed (4 at least): never looked at for this; (b) OTHER COINS, 2018 to 2026-08: BNB SOL UNI LINK ETC XLM NEO IOTA DASH VET QTUM EOS COMP SUSHI (the 4 final coins are not read); they share the common move, so this is a weaker proof than (a); (c) the years where it was seen, for size.
MARK for 1, fixed now: in 2018-21 joined, session, link under 0 by 2 errors AND under 0 in 3 of 4 years. Else it is an accident of 2022-26. MARK for 2: 2018-21 joined over 0 by 2 errors.
ATTACK, whatever the mark says: without its 20 best days; weekday nights only; rises and falls of the index apart; coins' own night in place of the index (does one need the index at all?); the futures' rule: known at 09:30, traded at 09:35 is not testable here, 10:00 is.
MONEY: against the jump when s is in its highest or lowest fifth of its last 180 nights; net of each coin's cost in and out (spread/by_coin.csv; 2022's before 2022; 12 bps a side for the other coins, a guess); both factors of rule 21.
GUESS: the sign holds to 2021 but under 2 errors (the tie with the index began in 2020); the hour after the close does not hold.
Why this can't leak: s uses SPY's open at 09:30 and coin prices at 09:30, ratio and spreads from nights before; the trade starts at 10:00."""
import json, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
import fetch as F
from pathlib import Path
HERE = Path(__file__).resolve().parent; OTHER = "BNB SOL UNI LINK ETC XLM NEO IOTA DASH VET QTUM EOS COMP SUSHI".split(); K = F.D / "coins_old_other.pkl"; F.HALF = ["2018-07-03", "2018-11-23", "2018-12-24", "2019-07-03", "2019-11-29", "2019-12-24", "2020-11-27", "2020-12-24", "2021-11-26"] + F.HALF; rng = np.random.default_rng(8)
def fetch():
    if K.exists(): d = F.yahoo("SPY", "1d", "2017-06-01"); d.to_pickle(F.D / "spy_long.pkl"); print("SPY", len(d), d.index[0], d.index[-1], d.isna().sum().to_dict()); return
    jobs = [(c + "USDT", str(m)) for c in F.COINS for m in pd.period_range("2017-12", "2021-10", freq="M")] + [(c + "USDT", str(m)) for c in OTHER for m in pd.period_range("2017-12", "2026-08", freq="M")]
    with ThreadPoolExecutor(24) as ex: got = [g for g in ex.map(F.month, jobs) if g[1] is not None]
    o = pd.DataFrame({s: pd.concat([x for k, x in got if k == s]).groupby(level=0).last() for s in sorted({g[0] for g in got})})[:F.END]; o.columns = [c[:-4] for c in o]; o.to_pickle(K); d = F.yahoo("SPY", "1d", "2017-06-01"); d.to_pickle(F.D / "spy_long.pkl"); print(o.shape, o.index[0], o.index[-1], len(d), o.apply(lambda s: str(s.first_valid_index())[:7]).to_dict())
def read():
    old, new = pd.read_pickle(K), pd.read_pickle(F.D / "coins.pkl"); ix = pd.date_range("2018-01-01", F.END, freq="30min"); ours = pd.concat([old.reindex(columns=F.COINS)[:"2021-10-31"], new[F.COINS]["2021-11-01 00:30":]]).reindex(ix); oth = old[OTHER].reindex(ix); d = pd.read_pickle(F.D / "spy_long.pkl"); day = d.index.tz_localize("UTC").tz_convert(F.NY).normalize().tz_localize(None); at = lambda t: pd.DatetimeIndex((day + pd.to_timedelta(t)).tz_localize(F.NY).tz_convert("UTC").tz_localize(None))
    S = pd.DataFrame({"open": d.open.to_numpy(), "close": d.close.to_numpy(), "o": at("09:30:00"), "c": at(["13:00:00" if str(x.date()) in F.HALF else "16:00:00" for x in day])}, index=day); S = S["2018":"2026-08-31"]; Y = S.index.year; jump = 100 * (S.open / S.close.shift(1) - 1); gap = pd.Series(S.index, S.index).diff().dt.days
    cost = pd.read_csv(HERE.parent / "spread/by_coin.csv", index_col=0).iloc[:, :5].apply(lambda s: pd.to_numeric(s.astype(str).str.split(" ").str[0], errors="coerce")); O, T = {}, "Observed; 2018-21 is where nothing was seen before. Link of the signal with the coins' next move (errors from 0 by slides).\n"
    def slide(x, y):
        q = (x.notna() & y.notna()).to_numpy(); a, b = x.to_numpy()[q], y.to_numpy()[q]
        if len(a) < 60: return None
        r = np.corrcoef(a, b)[0, 1]; return [round(float(r), 3), round(float(r / np.std([np.corrcoef(np.roll(a, i), b)[0, 1] for i in rng.integers(10, len(a) - 10, 500)])), 1)]
    f = lambda v: f"{v[0]:+.3f} ({v[1]:+.1f})" if v else ""; W = {"2018-21": Y <= 2021} | {str(k): Y == k for k in range(2018, 2027)} | {"2022-26": Y >= 2022, "2022, 25, 26": np.isin(Y, (2022, 2025, 2026))}
    for name, P in (("our coins", ours), ("other coins", oth)):
        p = lambda t: P.reindex(t).set_axis(S.index); av = lambda x: 100 * x.mean(axis=1).where(x.notna().sum(axis=1) >= 4); half = pd.Timedelta("30min"); ot, ct = pd.DatetimeIndex(S.o), pd.DatetimeIndex(S.c); night = av(p(ot) / p(ct).shift(1) - 1); e, xs = p(ot + half), p(ct); ses = av(xs / e - 1); dy = av(e.shift(-1) / e - 1)
        x, y = night.rolling(250, min_periods=100), jump; ratio = (y.rolling(250, min_periods=100).cov(night) / x.var()).shift(1); u = jump - ratio * night; z = lambda v: (v / v.rolling(60, min_periods=30).std().shift(1)).clip(-4, 4); s, bare, own = z(u), z(jump), z(night); best = (s * ses).sort_values().index[:20]
        V = {"session": (s, ses), "day": (s, dy), "session, the jump alone": (bare, ses), "session, the coins' own night": (own, ses), "session, without the 20 best days": (s.drop(best), ses), "session, after weekday nights": (s.where(gap < 3), ses), "session, index up in the night": (s.where(jump > 0), ses), "session, index down": (s.where(jump <= 0), ses)}
        O[name] = {n: {k: slide(a[w[np.isin(S.index, a.index)]] if len(a) < len(S) else a[w], (b.reindex(a.index))[w[np.isin(S.index, a.index)]] if len(a) < len(S) else b[w]) for k, w in W.items()} for n, (a, b) in V.items()}; T += f"\n**{name}**\n\n| | " + " | ".join(W) + " |\n|" + "---|" * (len(W) + 1) + "\n" + "\n".join(f"| {n} | " + " | ".join(f(v) for v in o.values()) + " |" for n, o in O[name].items()) + "\n"
        rk = 2 * s.rolling(180, min_periods=60).rank(pct=True) - 1; way = -np.sign(rk).where(rk.abs() > .6, 0).where(rk.notna()); M = {}
        for k, w in W.items():
            on = (w & (way != 0) & way.notna() & ses.notna()).to_numpy(); c = 12.0 if name == "other coins" else float(np.nanmean([cost[str(min(max(yy, 2022), 2026))].reindex(P.columns).mean() for yy in (Y[w])]))
            if on.sum() < 20: continue
            g = 100 * (way * ses)[on]; n = g / 2 - c; M[k] = {"bets": int(on.sum()), "right of 100": round(100 * float((g > 0).mean())), "gross bps a bet": round(float(g.mean()), 1), "net bps a dollar traded": round(float(n.mean()), 1), "error": round(float(n.std() / len(n) ** .5), 1), "x account a day": round(2 * on.sum() / w.sum() * 252 / 365, 2), "= % a day": round(float(n.mean() * 2 * on.sum() / w.sum() * 252 / 365 / 100), 3)}
        O[name]["money"] = M; T += "\nAgainst the night when it is in its outer fifths, 10:00 to 16:00:\n\n| Years | " + " | ".join(next(iter(M.values()))) + " |\n|" + "---|" * 8 + "\n" + "\n".join(f"| {k} | " + " | ".join(map(str, v.values())) + " |" for k, v in M.items()) + "\n"
        h = av(P.pct_change(fill_method=None)); st = h.index - half; ny = st.tz_localize("UTC").tz_convert(F.NY); m = (ny.hour == 17) & (ny.dayofweek < 4) ; q = h[m].groupby(ny[m].normalize().tz_localize(None)).sum(min_count=2).dropna(); yy = q.index.year; H = {}
        for k, w in {"2018-21": yy <= 2021, **{str(j): yy == j for j in range(2018, 2027)}, "2022-26": yy >= 2022}.items(): v = 100 * q[w]; H[k] = [round(float(v.mean()), 1), round(float(v.mean() / (v.std() / len(v) ** .5)), 1), int(len(v))]
        O[name]["hour after the close"] = H; T += "\nThe hour after the close, 17:00 to 18:00, Monday to Thursday, bps a day (errors): " + "; ".join(f"{k}: {v[0]:+.1f} ({v[1]:+.1f})" for k, v in H.items()) + "\n"
    a = O["our coins"]["session"]; ok1 = bool(a["2018-21"][0] < 0 and a["2018-21"][1] <= -2 and sum(a[str(k)][0] < 0 for k in range(2018, 2022) if a[str(k)]) >= 3); b = O["our coins"]["hour after the close"]["2018-21"]; O["marks"] = {"1 the night turned back": ok1, "2 the hour after the close": bool(b[1] >= 2)}; T += f"\nMARKS: {O['marks']}\n"; (HERE / "night.json").write_text(json.dumps(O, indent=1, default=float) + "\n"); (HERE / "night.md").write_text(T); print(T)
if __name__ == "__main__": {"fetch": fetch, "read": read}[sys.argv[1]]()
