"""Dig 6, `outside`: at which hours do the common moves come, how much is the outside world's, who moves first? AN OBSERVATION (BRIEFS.md rule 19), 2022-01 to 2026-08, each year apart; it proves nothing alone; no rule.   VENV_PYTHON outside/observe.py -> outside/table.json, outside/table.md
Written after the clock test passed (fetch.py clock), before any table (2026-12-24). Data and when each figure is known: fetch.py's header. AVERAGE COIN = mean move of our 25 coins, Binance spot, 8 coins at least.   ERRORS in brackets: how many times its error the figure is from "nothing special".
All hours are NEW YORK's, so summer time moves nothing: a block is the same hours of the stock market all year.
1 HOURS. Weekdays: ASIA 18:00-03:00 (the evening before counts to the next day), EUROPE 03:00-08:00, FIGURES 08:00-09:30 (announced figures come at 08:30), OPENING 09:30-11:00, MIDDAY 11:00-15:00, CLOSE 15:00-17:00, REST 17:00-18:00. WEEK-END Friday 17:00 to Sunday 18:00. US holidays count as weekdays.
  For each year: its share of the time; its share of the swing (sum of squared half hours); the SUM of the moves made there, % (what holding only then would have given before cost), error = root of the sum of the squares of the days' sums. Slid check: the same with the half hours of each day turned round the clock at random, 300 times, gives the size of the largest block sum by luck.
  Best and worst tenth of days (rise's definition, by year; days 00:00 UTC): the share of the day's move made in each block, against that block's share of the time.
2 THE TIE, same hour. (a) all years, day by day: coins against SPY in the SESSION (09:30 to 16:00) and in the NIGHT between (16:00 to the next 09:30, week-ends apart); link, and the coins' move for 1 % of the index. The half hours of the coins are read at the exact minutes. (b) 2025 and 2026, hour by hour: link with each outside market, and the share of the coins' hourly swing that the S&P explains, that all seven explain (one regression a year, so a little too kind), by block. (c) the dollar, all years, from Binance's euro.
  And in money: what is left of a year's sum of moves once the index's part (its move x the year's own ratio) is taken out.
3 WHO MOVES FIRST. (a) 2025 and 2026: the outside market's last 1, 4, 24 hours against the coins' NEXT 1, 4, 24 hours, and the reverse; hours where the futures trade. The coins' own last move of the same length is taken out (one regression a year). (b) all years: SPY's session against the coins' next night, SPY's night against the coins' next session, and the reverse, same treatment. Errors: slides inside the year, 300. Five minutes are not looked at: no free five-minute index was found for these years.
4 CLOSED AND REOPENS, all years: the coins' week-end move (Friday 16:00 to Monday 09:30) against SPY's jump over it; then the coins' Monday session and Monday to Tuesday 09:30 after a week-end up and down, after a jump up and down.
5 ANNOUNCED FIGURES, all years: inflation and jobs (08:30), central bank (14:00): the hour and a half that starts with the figure: share of the time, share of the swing, sum of the moves, and the same for the 24 hours that end at it (the wait) and that follow it.
CELLS are counted; at 2 errors about one in 20 comes by luck.
GUESSES, before looking: the moves of 2022 and 2025-26 come in the stock market's hours, mostly its opening and the hour of the figures; the falls more than the rises; Asia and the week-end are quiet; the tie is 0.4 to 0.5, largest in 2022 and 2025; nobody moves first by an hour; the week-end move says a little of the index's jump, and the coins do nothing after it.
Why this can't leak: every link of part 3 to 5 sets a move that ended at an hour against one that starts there; parts 1 and 2 are same-hour on purpose and can serve no rule."""
import json; from pathlib import Path
import numpy as np, pandas as pd
import fetch as F
HERE = Path(__file__).resolve().parent; YEARS = (2022, 2023, 2024, 2025, 2026); rng = np.random.default_rng(7); C = pd.read_pickle(F.D / "coins.pkl"); H = pd.read_pickle(F.D / "hourly.pkl"); S = pd.read_pickle(F.D / "spy.pkl"); P = C[F.COINS]; O, N = {}, 0
def avg(x): return x.mean(axis=1).where(x.notna().sum(axis=1) >= 8)
half = 100 * avg(P.pct_change(fill_method=None)); half = half["2022-01-01 00:30":]; st = half.index - pd.Timedelta("30min"); ny = st.tz_localize("UTC").tz_convert(F.NY); hm = ny.hour + ny.minute / 60; wd = ny.dayofweek; BL = ["ASIA", "EUROPE", "FIGURES", "OPENING", "MIDDAY", "CLOSE", "REST", "WEEK-END"]
def block(hm, wd): we = ((wd == 4) & (hm >= 17)) | (wd == 5) | ((wd == 6) & (hm < 18)); return np.where(we, "WEEK-END", np.select([(hm >= 18) | (hm < 3), hm < 8, hm < 9.5, hm < 11, hm < 15, hm < 17], BL[:6], "REST"))
B = pd.Series(block(hm, wd), half.index); Y = pd.Series(st.year, half.index); day = pd.Series(st.normalize(), half.index); pair = lambda s, e: f"{s:+.0f} ({s / e:+.1f})"
def slide(x, y, n=300):
    ok = np.isfinite(x) & np.isfinite(y); x, y = x[ok], y[ok]
    if len(x) < 40: return None
    r = np.corrcoef(x, y)[0, 1]; e = np.std([np.corrcoef(np.roll(x, i), y)[0, 1] for i in rng.integers(max(3, len(x) // 20), len(x) - max(3, len(x) // 20), n)]); return [round(float(r), 3), round(float(r / e), 1)]
def clear(x, own):
    ok = np.isfinite(x) & np.isfinite(own); o = np.full(len(x), np.nan); X = np.c_[np.ones(ok.sum()), own[ok]]; o[ok] = x[ok] - X @ np.linalg.lstsq(X, x[ok], rcond=None)[0]; return o
f1 = lambda v: f"{v[0]:+.2f} ({v[1]:+.1f})" if v else ""; T = "Observed, 2022-01 to 2026-08: proves nothing alone.\n"
def table(head, rows): return "\n| " + " | ".join(map(str, head)) + " |\n|" + "---|" * len(head) + "\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in rows) + "\n"
# 1
rows, luck = [], {}
for b in BL:
    r = [b]; O[b] = {}
    for k in YEARS:
        m = (Y == k) & half.notna(); w = m & (B == b); s = half[w].sum(); e = (half[w].groupby(day[w]).sum() ** 2).sum() ** .5; O[b][str(k)] = {"time": round(100 * w.sum() / m.sum(), 1), "swing": round(100 * (half[w] ** 2).sum() / (half[m] ** 2).sum(), 1), "sum %": round(float(s), 1), "errors": round(float(s / e), 1)}; N += 1; r.append(f"{O[b][str(k)]['swing']:.0f}; {pair(s, e)}")
    rows.append([f"{b} ({O[b]['2025']['time']:.0f})"] + r[1:])
for k in YEARS:
    m = (Y == k) & half.notna(); a = half[m].to_numpy(); q = B[m].to_numpy(); luck[str(k)] = []
    M = a[: len(a) // 48 * 48].reshape(-1, 48); Q = q[: len(M) * 48]
    for _ in range(300): z = pd.Series(np.concatenate([np.roll(d, i) for d, i in zip(M, rng.integers(0, 48, len(M)))])).groupby(Q).sum(); luck[str(k)].append(z.abs().max())
    luck[str(k)] = [round(float(np.quantile(luck[str(k)], q))) for q in (.5, .95)]
T += "\n**1 Hours (New York). Share of the year's swing; sum of the moves made there, % (errors).** In brackets, share of the time." + table(["Block", *YEARS], rows + [["whole year, sum"] + [f"{half[Y == k].sum():+.0f}" for k in YEARS], ["largest block by luck: middle, 95 of 100"] + [str(luck[str(k)]) for k in YEARS]])
dm = half.groupby(day).sum(min_count=40); dy = dm.index.year; g = dm.groupby(dy); best, worst = dm >= g.transform(lambda x: x.quantile(.9)), dm <= g.transform(lambda x: x.quantile(.1)); part = half.groupby([day, B]).sum().unstack().reindex(columns=BL)
rows = [[b] + [f"{100 * part[b][best & (dy == k)].sum() / dm[best & (dy == k)].sum():.0f} / {100 * part[b][worst & (dy == k)].sum() / dm[worst & (dy == k)].sum():.0f}" for k in YEARS] for b in BL]; O["best and worst days, share of the move"] = {r[0]: r[1:] for r in rows}
T += "\n**Best / worst tenth of days: share of their move made in each block, of 100**" + table(["Block", *YEARS], rows)
hh = pd.Series(np.where(B == "WEEK-END", -1, ny.hour), half.index); O["by hour, sum %"] = {str(k): {str(h): round(float(half[(Y == k) & (hh == h)].sum()), 1) for h in range(24)} for k in YEARS}; T += "\n**Weekdays, by New York hour: sum of the moves, %**" + table(["Year", *range(24)], [[k] + [f"{v:+.0f}" for v in O["by hour, sum %"][str(k)].values()] for k in YEARS])
# 2
L = lambda t: P.reindex(pd.DatetimeIndex(t)).reset_index(drop=True); po, pc = L(S.open_at), L(S.close_at); ses, nig = 100 * avg(pc / po - 1), 100 * avg(po.shift(-1) / pc - 1); xs, xn = 100 * (S.close / S.open - 1), 100 * (S.open.shift(-1) / S.close - 1); gap = (S.day.shift(-1) - S.day).dt.days; yy = S.day.dt.year; week = gap >= 3
def tie(y, x, m): q = m & y.notna() & x.notna(); c = np.corrcoef(x[q], y[q])[0, 1]; return [round(float(c), 2), round(float(c * (q.sum() - 2) ** .5 / (1 - c * c) ** .5), 1), round(float(np.polyfit(x[q], y[q], 1)[0]), 1), round(float((y[q] - np.polyfit(x[q], y[q], 1)[0] * x[q]).sum())), round(float(y[q].sum())), round(float(x[q].sum()))]
O["tie by day"] = {n: {str(k): tie(a, b, m & (yy == k)) for k in YEARS} for n, a, b, m in (("session", ses, xs, S.day.notna()), ("night, weekdays", nig, xn, ~week), ("over the week-end", nig, xn, week))}; N += 15
T += "\n**2a The tie, day by day: link with SPY (errors); coins' % for 1 % of the index; year's sum of the coins, of the index, what is left of the coins without the index's part**" + table(["When", *YEARS], [[n] + [f"{v[0]:.2f} ({v[1]:.0f}); x{v[2]}; {v[4]:+d}, {v[5]:+d}, {v[3]:+d}" for v in o.values()] for n, o in O["tie by day"].items()])
A = 100 * avg(P[P.index.minute == 0].pct_change(fill_method=None)); R = 100 * H.pct_change(fill_method=None); sh = R.index - pd.Timedelta("1h"); nh = sh.tz_localize("UTC").tz_convert(F.NY); RB = pd.Series(block(nh.hour + .5, nh.dayofweek), R.index); RB = RB.replace({"FIGURES": "FIGURES (8 to 9)"}); RB[(nh.hour == 9) & (RB != "WEEK-END")] = "OPENING (9 to 11)"; RB = RB.replace("OPENING", "OPENING (9 to 11)"); a = A.reindex(R.index); O["tie by hour"], rows = {}, []
def r2(y, X): q = y.notna() & X.notna().all(axis=1); Z = np.c_[np.ones(q.sum()), X[q]]; e = y[q] - Z @ np.linalg.lstsq(Z, y[q], rcond=None)[0]; return 100 * (1 - e.var() / y[q].var())
for n in R: O["tie by hour"][n] = {str(k): slide(R[n][R.index.year == k].to_numpy(), a[R.index.year == k].to_numpy()) for k in (2025, 2026)}; N += 2; rows.append([n] + [f1(v) for v in O["tie by hour"][n].values()])
six = R[["SP", "nasdaq", "notes", "gold", "oil", "dollar"]]; rows += [["share of the hourly swing the S&P explains, of 100"] + [round(r2(a[R.index.year == k], R[["SP"]][R.index.year == k])) for k in (2025, 2026)], ["the six futures and the dollar together"] + [round(r2(a[R.index.year == k], six[R.index.year == k])) for k in (2025, 2026)]]
for b in ["ASIA", "EUROPE", "FIGURES (8 to 9)", "OPENING (9 to 11)", "MIDDAY", "CLOSE"]: rows.append([f"S&P explains, {b}"] + [round(r2(a[(R.index.year == k) & (RB == b)], R[["SP"]][(R.index.year == k) & (RB == b)])) for k in (2025, 2026)])
O["explains"] = {r[0]: r[1:] for r in rows[7:]}; T += "\n**2b The same hour, link of the coins with each outside market (errors)**" + table(["Market", 2025, 2026], rows)
eu = 100 * C.euro[C.index.minute == 0].pct_change(fill_method=None); O["euro, same hour"] = {str(k): slide(eu[eu.index.year == k].to_numpy(), A.reindex(eu.index)[eu.index.year == k].to_numpy()) for k in YEARS}; N += 5; T += "\n**2c The euro against the dollar, same hour, all years**" + table(["", *YEARS], [["link"] + [f1(v) for v in O["euro, same hour"].values()]])
# 3
lc = np.log(P[P.index.minute == 0]); rows, O["first, by hour"] = [], {}
def mv(x, h): return 100 * (x - x.shift(h))
Lc = pd.Series(np.nan_to_num(A / 100), A.index).pipe(np.log1p).cumsum(); XX = {n: np.log(H[n]).reindex(A.index).ffill(limit=3) for n in H} | {"euro": np.log(C.euro.reindex(A.index))}; open_ = H.SP.reindex(A.index).notna()
for n, x in XX.items():
    ks = YEARS if n == "euro" else (2025, 2026)
    for who in ("it first", "coins first"):
        for h in (1, 4, 24):
            u, v = (x, Lc) if who == "it first" else (Lc, x); past, own, nxt = mv(u, h), mv(v, h), mv(v, h).shift(-h); o = {}
            for k in ks: m = ((A.index.year == k) & (open_ if n != "euro" else True)); m = np.asarray(m); o[str(k)] = slide(clear(past[m].to_numpy(), own[m].to_numpy()), nxt[m].to_numpy()); N += 1
            O["first, by hour"][f"{n}|{who}|{h}"] = o; rows.append([n, who, h] + [f1(o.get(str(k))) for k in YEARS])
T += "\n**3a Who moves first: its last h hours against the other's next h (own last move taken out)**" + table(["Market", "Who", "h", *YEARS], rows)
pairs = {"SPY's session, coins' night after": (xs, ses, nig), "coins' session, SPY's night after": (ses, xs, xn), "SPY's night, coins' session after": (xn.shift(1), nig.shift(1), ses), "coins' night, SPY's session after": (nig.shift(1), xn.shift(1), xs)}; O["first, by day"] = {n: {str(k): slide(clear(p[yy == k].to_numpy(), o[yy == k].to_numpy()), z[yy == k].to_numpy()) for k in YEARS} for n, (p, o, z) in pairs.items()}; N += 20
T += "\n**3b The same by session and night, all years**" + table(["", *YEARS], [[n] + [f1(v) for v in o.values()] for n, o in O["first, by day"].items()])
# 4
i = np.where(week)[0]; i = i[i + 2 < len(S)]; W = pd.DataFrame({"year": yy.to_numpy()[i], "coins' week-end": nig.to_numpy()[i], "jump": xn.to_numpy()[i], "session after": ses.to_numpy()[i + 1], "day after": (100 * avg(po.shift(-1) / po - 1)).to_numpy()[i + 1], "index session after": xs.to_numpy()[i + 1]}); rows, O["week-end"] = [], {}
for n, f in {"after a week-end up for coins": W["coins' week-end"] > 0, "after one down": W["coins' week-end"] <= 0, "after a jump up of the index": W["jump"] > 0, "after one down of the index": W["jump"] <= 0}.items():
    r = [n]
    for k in YEARS:
        z = W[f & (W.year == k)]; q = [[round(float(z[c].mean()), 2), round(float(z[c].mean() / (z[c].std() / len(z) ** .5)), 1)] for c in ("session after", "day after")]; O["week-end"][f"{n}|{k}"] = q; N += 2; r.append(f"{f1(q[0])}; {f1(q[1])}")
    rows.append(r)
T += "\n**4 Week-ends: the coins' next session; next day, % (errors)** (their tie with the index's jump is in 2a)" + table(["", *YEARS], rows)
# 5
cal = pd.read_csv(HERE.parent / "events/share/calendar.csv", parse_dates=["utc"]); rows, O["figures"] = [], {}; pos = pd.Series(range(len(half)), half.index)
for kind, n in (("cpi", "inflation"), ("jobs", "jobs"), ("fomc", "central bank")):
    for w, (a0, a1) in {"24 h before": (-48, 0), "hour and a half from it": (0, 3), "the 24 h from it": (0, 48)}.items():
        r = [f"{n}, {w}"]
        for k in YEARS:
            t = cal[(cal.kind == kind) & (cal.utc.dt.year == k) & (cal.utc <= F.END - pd.Timedelta("2D"))].utc + pd.Timedelta("30min"); p = pos.reindex(t).dropna().astype(int); X = np.array([half.to_numpy()[max(0, j + a0):j + a1] .sum() for j in p]); Q = np.concatenate([half.to_numpy()[max(0, j + a0):j + a1] for j in p]); al = half[Y == k]; e = (X ** 2).sum() ** .5
            O["figures"][f"{n}|{w}|{k}"] = {"days": len(p), "time": round(100 * len(Q) / len(al), 1), "swing": round(100 * float((Q ** 2).sum() / (al ** 2).sum()), 1), "sum": round(float(X.sum()), 1), "errors": round(float(X.sum() / e), 1)}; N += 1; r.append(f"{O['figures'][f'{n}|{w}|{k}']['time']:.1f}; {O['figures'][f'{n}|{w}|{k}']['swing']:.0f}; {pair(X.sum(), e)}")
        rows.append(r)
T += "\n**5 Announced figures: share of the time; of the swing; sum of the moves, % (errors)**" + table(["", *YEARS], rows) + f"\nCells looked at: {N}.\n"; O["cells"] = N; O["luck"] = luck
if __name__ == "__main__": (HERE / "table.json").write_text(json.dumps(O, indent=1, default=float) + "\n"); (HERE / "table.md").write_text(T); print(T)
