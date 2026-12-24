"""Dig 11: 12 ideas published for stock indices, metals, oil and currencies, on 26 funds (RUN.md: list, marks and expectations, committed before any price).   python = /root/venv/bin/python -W ignore
  second_book.py fetch | test | read      -> ~/second_book/raw.pkl, dates.json, rates.csv (outside git) | nothing | second_book.json, .md, daily.csv.gz
Why this can't leak: nothing after END is asked for (asserted); a size W[t] is decided at the close of t from closes to t (or the calendar) and earns after its fill; `test` changes the future and checks that no earlier size moves."""
import json, re, subprocess, sys, time
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; D = Path.home() / "second_book"; D.mkdir(exist_ok=True); END = "2021-12-31"; COST = 9e-4
TEN = "SPY QQQ IWM EWJ EWG EWU EWZ FXI EWY EWA".split(); RAWM = "GLD SLV CPER USO BNO UNG PPLT PALL CORN WEAT SOYB UGA DBB".split(); CUR = "FXE FXB FXF".split(); ALL = TEN + RAWM + CUR; LAND = [s for s in TEN if s not in ("QQQ", "IWM")]; LISTED = "GLD SLV CPER USO BNO UNG SPY QQQ".split()
MON = {m: i + 1 for i, m in enumerate("January February March April May June July August September October November December".split())}
def web(u):
    for i in range(6):
        r = subprocess.run(["curl", "-sL", "-m", "60", "-A", "Mozilla/5.0 research-client", u], capture_output=True, text=True).stdout
        if len(r) > 500: return r
        time.sleep(6 * (i + 1))
    raise SystemExit("no answer: " + u)
def fetch():
    R = {}; stop = int(pd.Timestamp(END).timestamp()) + 86400
    for s in ALL + ["%5EIRX"]:
        q = json.loads(web(f"https://query2.finance.yahoo.com/v8/finance/chart/{s}?period1=725846400&period2={stop}&interval=1d&events=div"))["chart"]["result"][0]; q.pop("meta"); x = q["indicators"]["quote"][0]
        d = pd.DataFrame({k: x[k] for k in ("open", "high", "low", "close", "volume")} | {"adj": q["indicators"]["adjclose"][0]["adjclose"]}, index=pd.to_datetime(q["timestamp"], unit="s").normalize()); assert d.index.max() <= pd.Timestamp(END), s; R[s] = d[~d.index.duplicated()]; print(s, len(d), d.index[0].date(), d.index[-1].date(), flush=True); time.sleep(.4)
    pd.to_pickle(R, D / "raw.pkl"); F = []
    for y in range(1994, min(int(END[:4]), 2020) + 1):
        t = re.sub(r"<[^>]*>", " ", web(f"https://www.federalreserve.gov/monetarypolicy/fomchistorical{y}.htm")); F += [(y, m.group(0)) for m in re.finditer(r"(?:[A-Z][a-z]{2}/[A-Z][a-z]{2}|January|February|March|April|May|June|July|August|September|October|November|December)[A-Za-z0-9/ ,\-–]*?(?:\([^)]*\))?\s*(?:Meeting|Conference Call)[^\n<]{0,40}", t)]
    if END >= "2021":
        t = re.sub(r"[ \t\n\r]+", " ", re.sub(r"<[^>]*>", " ", web("https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm")))
        for y in range(2021, int(END[:4]) + 1): b = t.split(f"{y} FOMC Meetings")[1].split("FOMC Meetings")[0]; F += [(y, f"{m.group(1)} {m.group(2)} Meeting {m.group(3) or ''}") for m in re.finditer(r"((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*(?:/[A-Z][a-z]+)?) (\d{1,2}(?:-\d{1,2})?)\*? (\([^)]*\))?", b)]
    (D / "dates.txt").write_text("\n".join(f"{y} {' '.join(x.split())}" for y, x in F)); (D / "rates.csv").write_text(web(f"https://data.snb.ch/api/cube/zimoma/data/csv/en?fromDate=2004-01&toDate={END[:7]}"))
def fed():
    """Last day of each scheduled meeting."""
    out = []
    for l in (D / "dates.txt").read_text().splitlines():
        y, x = int(l[:4]), l[5:]
        if re.search("unscheduled|conference call|notation|cancel", x, re.I): continue
        ms = [MON[k] for k in MON if re.search(rf"\b{k[:3]}", x)]; n = [int(v) for v in re.findall(r"\b(\d{1,2})\b", x.replace(str(y), ""))]
        if ms and n: a = pd.Timestamp(y, ms[0], n[0]); m = a.month if n[-1] >= n[0] else a.month % 12 + 1; assert m == a.month or len(ms) == 2, l; out.append(pd.Timestamp(y, m, n[-1]))
    x = pd.DatetimeIndex(sorted(set(out))); return x[~x.isin(x - pd.Timedelta("1D"))]      # two days listed as two meetings (2003-09) are one: the last day
def prices(R=None):
    """Open, high, low, close adjusted alike; the last close where a day has no volume or no row (elsewhere/run.py's rule); the bill rate a day."""
    R = R or pd.read_pickle(D / "raw.pkl"); cal = R["SPY"].dropna(subset=["close"]).index; P = {}
    for s in ALL:
        d = R[s].dropna(subset=["open", "high", "low", "close", "adj"]); d = d[(d.close > 0) & (d.open > 0) & (d.volume > 0)]; f = d.adj / d.close; x = pd.DataFrame({k: d[k] * f for k in ("open", "high", "low", "close")}); x["high"], x["low"] = x.max(axis=1), x.min(axis=1); x["traded"] = 1.; x = x.reindex(cal[cal >= x.index[0]]); x["close"] = x.close.ffill()
        for k in ("open", "high", "low"): x[k] = x[k].fillna(x.close)
        P[s] = x
    I = R["%5EIRX"].close; rf = I.reindex(cal.union(I.index)).ffill().reindex(cal).fillna(3.) / 25200; return {k: pd.DataFrame({s: P[s][k] for s in ALL}).reindex(cal) for k in ("open", "high", "low", "close", "traded")}, rf
def ends(cal): m = pd.Series(cal.to_period("M"), cal); return (m != m.shift(-1)).to_numpy()      # a month's last trading day, known from the exchange's calendar (the data ends on a month's end)
def monthly(W, cal): return W[ends(cal)].reindex(cal).ffill()
def even(S): n = S.notna().sum(axis=1).replace(0, np.nan); return S.div(n, axis=0)      # equal shares over the markets that can act
def ideas(P, rf, fd, rates):
    """name -> (sizes decided at each close, fill, markets of the 'just holding' comparison)"""
    C, O, H, L = P["close"], P["open"], P["high"], P["low"]; cal = C.index; X = C.pct_change(fill_method=None).sub(rf.shift(1), axis=0); have = C.notna(); out = {}; E = ends(cal); per = cal.to_period("M")
    one = lambda ms: have[ms].astype(float).where(have[ms]); flag = lambda f, ms: one(ms).mul(pd.Series(np.asarray(f, float), cal), axis=0)
    c = C[["SPY", "QQQ"]]; d = c.diff(); wil = lambda z: z.ewm(alpha=.5, adjust=False, min_periods=2).mean(); rsi = 100 * wil(d.clip(lower=0)) / wil(d.abs()); inn = (c > c.rolling(200).mean()) & (rsi < 5); off = c > c.rolling(5).mean(); w = pd.DataFrame(np.nan, cal, c.columns); w[off] = 0.; w[inn & ~off] = 1.; out["1 short fall in a rising index"] = (even(w.ffill().fillna(0).where(c.rolling(200).mean().notna())), "open", ["SPY", "QQQ"])
    b = (C - L)[TEN] / (H - L)[TEN].replace(0, np.nan); w = ((b <= .2).astype(float) - (b >= .8).astype(float)).where(P["traded"][TEN] == 1, 0.); out["2 weak or strong close"] = (even(w.where(have[TEN])), "open", TEN)
    n = pd.Series(1, cal).groupby(per).cumsum().to_numpy(); left = pd.Series(1, cal)[::-1].groupby(per[::-1]).cumsum()[::-1].to_numpy(); out["3 turn of the month"] = (even(flag((left <= 2) | (n <= 2), TEN)), "close", TEN)      # held over days -1, +1, +2, +3: decided at -2, -1, +1, +2
    out["4 night against day"] = (even(one(["SPY", "QQQ"])), "night", ["SPY", "QQQ"])
    ex = (1 + X.fillna(0)).cumprod().where(have); v = np.sqrt(X.pow(2).ewm(com=60, min_periods=60).mean().sub(X.ewm(com=60, min_periods=60).mean().pow(2)) * 261); out["5 trend, 26 markets"] = (monthly(even((np.sign(ex / ex.shift(252) - 1) * .4 / v)[ALL]), cal), "open", ALL)
    q = C.pct_change(fill_method=None)[TEN]; g = q.pow(2).groupby(per).transform("sum", min_count=15); out["6 less when it swings"] = (monthly(even(.15 ** 2 / 12 / g), cal), "open", TEN)
    nxt = np.r_[cal.month[1:], cal[-1].month % 12 + 1 if E[-1] else cal[-1].month]; out["7 gold in autumn"] = (flag(np.isin(nxt, (9, 11)), ["GLD"]), "close", ["GLD"]); out["8 stocks in winter"] = (even(flag(np.isin(nxt, (11, 12, 1, 2, 3, 4)), TEN)), "close", TEN)
    M = (1 + X.fillna(0)).groupby(per).prod().sub(1).where(have.groupby(per).first() & have.groupby(per).last()); M = M.where(have.groupby(per).sum() >= 15); same = pd.DataFrame(np.nan, M.index, M.columns)
    for i, m in enumerate(M.index):
        k = [i + 1 - 12 * j for j in range(1, 21) if i + 1 - 12 * j >= 0]; z = M.iloc[k]; same.iloc[i] = z.mean().where(z.notna().sum() >= 5)
    def ls(S, how):
        A = []
        for ms in (RAWM, LAND):
            s = S[ms]; k = s.notna().sum(axis=1); r = s.rank(axis=1)
            w = ((r.gt(k - 3, axis=0)).astype(float) - (r <= 3).astype(float)) / 3 if how == "three" else r.sub((k + 1) / 2, axis=0)
            if how == "rank": w = w.div(w.clip(lower=0).sum(axis=1).replace(0, np.nan), axis=0)
            A.append(w.where(s.notna()).where(k >= 6, np.nan))
        ok = sum(a.notna().any(axis=1).astype(float) for a in A).replace(0, np.nan); return pd.concat(A, axis=1).fillna(0).div(ok, axis=0)
    def at(W): z = W.copy(); z.index = cal[E][:len(z)] if len(z) == E.sum() else None; return z.reindex(cal).ffill()
    out["9 same month of past years"] = (at(ls(same, "three")), "open", RAWM + LAND); out["10 last year's winners"] = (monthly(ls(ex.shift(21) / ex.shift(252) - 1, "rank"), cal), "open", RAWM + LAND)
    day = pd.Series(cal, cal).shift(-1).isin(fd).to_numpy(); out["11 before the Fed"] = (flag(day, ["SPY"])["1994":], "close", ["SPY"])
    us = rf * 25200; r = rates.shift(1); r = pd.DataFrame({f: r[f].reindex(per).to_numpy() for f in CUR}, cal); out["12 carry"] = (monthly(even(np.sign(r.sub(us, axis=0)).where(have[CUR])), cal), "open", CUR); return {k: (w.reindex(cal), f, m) for k, (w, f, m) in out.items()}
def account(W, fill, P, rf, cost=COST, more=0.):
    """Day by day: gain after costs, money traded, sizes held; from the first day the idea could act."""
    C, O = P["close"][W.columns], P["open"][W.columns]; a = W.notna().any(axis=1).to_numpy().argmax(); w = W.fillna(0.); r = C / C.shift(1) - 1; on = (O / C.shift(1) - 1).fillna(0); r = r.fillna(0); f = rf.shift(1).fillna(0); w1, w2 = w.shift(1).fillna(0), w.shift(2).fillna(0)
    if fill == "night": g = w1 * on.sub(f, axis=0); t = 2 * w1.abs(); g2 = w1
    elif fill == "close": g = w1 * r.sub(f, axis=0); t = (w1 - w2).abs(); g2 = w1
    else: g = w2 * on.sub(f, axis=0) + w1 * (r - on); t = (w1 - w2).abs(); g2 = w1      # the night with the old size, the day with the new one
    d = pd.DataFrame({"net": g.sum(axis=1) - cost * t.sum(axis=1) - more / 252 * g2.clip(lower=0).sum(axis=1), "gross": g.sum(axis=1), "traded": t.sum(axis=1), "size": g2.abs().sum(axis=1)}); return d.iloc[a + 1:], g.iloc[a + 1:]
sh = lambda d: float(d.mean() / d.std() * 252 ** .5) if len(d) > 20 and d.std() > 0 else np.nan
tt = lambda d: float(d.mean() / d.std() * len(d) ** .5) if len(d) > 20 and d.std() > 0 else np.nan
def rates_():
    d = pd.read_csv(D / "rates.csv", sep=";", skiprows=3, encoding="utf-8-sig"); d["Value"] = pd.to_numeric(d.Value, errors="coerce"); d = d.pivot(index="Date", columns="D0", values="Value"); d.index = pd.PeriodIndex(d.index, freq="M"); return pd.DataFrame({"FXE": d.EURIBOR, "FXB": d.SONIA, "FXF": d.SARON})
def test():
    R = pd.read_pickle(D / "raw.pkl"); P, rf = prices(R); fd, rt = fed(), rates_(); print("days", len(rf), rf.index[0].date(), rf.index[-1].date()); print("Fed meetings a year", pd.Series(1, fd).groupby(fd.year).sum().to_dict(), "| not a trading day:", [str(x.date()) for x in fd if x not in rf.index]); print("rates", rt.dropna().index[[0, -1]].tolist(), rt.isna().sum().to_dict())
    A = ideas(P, rf, fd, rt); rng = np.random.default_rng(0)
    for cut in ("2008-10-15", "2013-05-31", "2018-02-05"):      # the future changed after `cut`: no size decided to that day may move
        Q = {k: v.copy() for k, v in P.items()}; late = rf.index > cut; z = np.exp(rng.normal(0, .05, (late.sum(), len(ALL))))
        for k in ("open", "high", "low", "close"): Q[k].loc[late] = Q[k].loc[late] * z
        rr = rt.copy(); rr[rr.index >= pd.Period(cut, "M")] += 5.; B = ideas(Q, rf, fd, rr); assert all(np.allclose(A[k][0][:cut], B[k][0][:cut], equal_nan=True) for k in A), cut; assert sum(not np.allclose(A[k][0].fillna(0), B[k][0].fillna(0)) for k in A) >= 7
    print("sizes do not see the future: ok (3 dates)")
    cal = pd.bdate_range("2020-01-01", periods=6); c = pd.DataFrame({"a": [100, 110, 121, 121, 133.1, 133.1]}, cal); o = pd.DataFrame({"a": [100, 105, 121, 110, 121, 133.1]}, cal); w = pd.DataFrame({"a": [0, 1, 1, 0, 0, 0.]}, cal); z = pd.Series(0., cal); T = {"close": c, "open": o}; f = lambda k: account(w, k, T, z)[0].gross.round(6).tolist()
    # bought on the size of day 1: at the next open (121, no gain that day), held to the open of day 4 (121/121-1); at the close of day 1 (110), held to the close of day 3
    assert np.allclose(f("close"), [0, .1, 0, 0, 0]) and np.allclose(f("open"), [0, 0, 0, 0, 0]) and np.allclose(f("night"), [0, .1, 110 / 121 - 1, 0, 0]), (f("close"), f("open"), f("night")); x = account(w, "close", T, z)[0]; assert np.allclose(x.gross - x.net, COST * x.traded) and x.traded.sum() == 2; print("fills and costs by hand: ok")
    for k, (W, fl, _) in A.items(): print(k, "| first size", W.notna().any(axis=1).idxmax().date(), "| days with a size, %", round(100 * float((W.fillna(0).abs().sum(axis=1) > 0).mean())), "| largest total size", round(float(W.abs().sum(axis=1).max()), 2))
def read():
    sys.path[:0] = [str(HERE.parent / "size"), str(HERE.parent)]; import mix; P, rf = prices(); A = ideas(P, rf, fed(), rates_()); PUB = [2008, 2013, None, 2008, 2012, 2017, 2013, 2002, 2013, 2013, 2011, 2013]; other = {"open": "close", "close": "open", "night": "night"}; bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0][:END]; out, N = {}, {}; r2 = lambda x, k=2: None if x is None or x != x else round(float(x), k)
    def describe(d, hold, k):
        wk = pd.concat({"b": bot, "o": d.net.reindex(bot.index).fillna(0)}, axis=1).resample("7D").sum(); y = pd.concat([d.net, hold], axis=1).dropna().to_numpy(); X = np.c_[np.ones(len(y)), y[:, 1]]; b = np.linalg.lstsq(X, y[:, 0], rcond=None)[0]; e = y[:, 0] - X @ b; se = (e @ e / (len(y) - 2) * np.linalg.inv(X.T @ X)[0, 0]) ** .5; q = d.traded.sum()
        return {"from": str(d.index[0].date()), "sharpe": r2(sh(d.net)), "t": r2(tt(d.net)), "t before costs": r2(tt(d.gross)), "by stretch": {f"{a}-{str(z)[2:]}": r2(sh(d.net[str(a):str(z)])) for a, z in ((1993, 2001), (2002, 2007), (2008, 2012), (2013, 2017), (2018, 2021))}, "holding the same markets": r2(sh(hold[d.index[0]:])), "t left once holding is out": r2(b[0] / se), "bps gained a dollar traded, after costs": r2(1e4 * d.net.sum() / q, 1), "account traded a day, at size 1": r2(d.traded.mean(), 3), "days in the market, %": r2(100 * (d["size"] > 0).mean(), 0), "link with the bot 2018-21": r2(wk.b.corr(wk.o))}
    HOLD = lambda ms: account(even(P["close"][ms].notna().astype(float).where(P["close"][ms].notna())), "close", P, rf, 0.)[0].gross
    for (k, (W, fl, ms)), y in zip(A.items(), PUB):
        d, _ = account(W, fl, P, rf); N[k] = d.net; v = describe(d, HOLD(ms), k); after = d.net[str(y + 1):] if y else d.net; L = [s for s in ms if s in LISTED]; v["years after its publication"] = [r2(sh(after)), r2(tt(after))]
        if set(L) != set(ms) and L: WL = W[L]; WL = even(WL.where(P["close"][L].notna())) .mul(W.notna().sum(axis=1), axis=0) if k[:2] not in ("9 ", "10") else W[L]; v["on the listed markets alone"] = [r2(sh(account(WL, fl, P, rf)[0].net)), " ".join(L)]
        else: v["on the listed markets alone"] = [v["sharpe"], " ".join(L)] if L else [None, "none"]
        v["the other fill"] = r2(sh(account(W, other[fl], P, rf)[0].net)); v["5 % a year on longs"] = r2(sh(account(W, fl, P, rf, more=.05)[0].net)); v["double cost"] = r2(sh(account(W, fl, P, rf, 2 * COST)[0].net))
        lk = v["on the listed markets alone"][0]; v["MARKS"] = {"1 t 2.5": bool(v["t"] >= 2.5), "2 after publication": bool(v["years after its publication"][0] > 0), "3 can be held": bool(lk is not None and lk > 0 and lk >= .5 * v["sharpe"])}; out[k] = v
    X = pd.DataFrame(N); V = pd.DataFrame({k: mix.swing(X[k].dropna()).reindex(X.index) for k in X}); Z = (.01 / V).replace(np.inf, np.nan); n = Z.notna().sum(axis=1).replace(0, np.nan); b = (Z * X).sum(axis=1).div(n).where(n >= 3).dropna(); d = pd.DataFrame({"net": b, "gross": b, "traded": 1., "size": 1.}); v = describe(d, HOLD(ALL), "13"); N["13 the whole book"] = b
    out["13 the whole book"] = {a: z for a, z in v.items() if a in ("from", "sharpe", "t", "by stretch", "holding the same markets", "t left once holding is out", "link with the bot 2018-21")} | {"MARKS": {"1 t 2.9": bool(v["t"] >= 2.9)}}; Y = pd.DataFrame(N); out["links between the ideas, largest"] = [[a[:28], c[:28], r2(z)] for (a, c), z in Y.iloc[:, :12].corr().where(np.triu(np.ones((12, 12)), 1) > 0).stack().sort_values(key=abs, ascending=False).head(5).items()]
    keys = [k for k in out["2 weak or strong close"] if k != "MARKS"]; t = ["# Second book: 12 published ideas to 2021, after 9 bps a side (`second_book.py read`; rules in RUN.md)", "", "| | " + " | ".join(keys + ["marks passed"]) + " |", "|" + "---|" * (len(keys) + 2)]
    t += [f"| {k} | " + " | ".join(str(v.get(q, "")) for q in keys) + f" | {', '.join(a for a, z in v['MARKS'].items() if z) or 'none'} |" for k, v in out.items() if isinstance(v, dict)] + ["", f"Largest links between the ideas: {out['links between the ideas, largest']}"]
    (HERE / "second_book.json").write_text(json.dumps(out, indent=1) + "\n"); (HERE / "second_book.md").write_text("\n".join(t) + "\n"); Y.to_csv(HERE / "daily.csv.gz", float_format="%.6g"); print("\n".join(t))
if __name__ == "__main__": {"fetch": fetch, "test": test, "read": read}[sys.argv[1]]()
