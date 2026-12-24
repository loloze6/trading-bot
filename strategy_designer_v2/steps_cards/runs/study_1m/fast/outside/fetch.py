"""Dig 6, `outside`: what happens outside crypto beside our coins, 2021-12 to 2026-08-31 (nothing later is kept). Free, no key.   VENV_PYTHON outside/fetch.py coins | markets | clock -> /root/cache/outside (outside git)
coins    Binance's archive, spot, 30-minute candles of our 25 coins, EURUSDT (euros in dollars, day and night, week-ends too: the dollar seen from inside crypto) and PAXGUSDT (gold). Close, stamped at the candle's END, UTC.
markets  Yahoo: S&P 500, Nasdaq, 10-year notes, gold, oil futures, the dollar index, the VIX: hourly from 2024-12-26 (Yahoo keeps 730 days), stamped at the candle's END; daily opens and closes of SPY (09:30 and 16:00 New York time) from 2021-12, not adjusted for dividends.
KNOWN WHEN (why this can't leak): a candle's close is known at its end. Yahoo stamps the START in seconds since 1970 (no time zone in it); END = start + 1 hour, or the first whole hour after the start for the candles that begin off the hour. Futures rest from 17:00 to 18:00 New York time: their last close is held, no longer than 3 hours; week-ends are empty.
         A daily candle's open counts at 09:30, its close at 16:00 New York time; short days (13:00) are found by the calendar of half days below.
clock    the test asked for before any table: the hour of sudden known days in each file, and the link of the coins with the S&P at shifts of -3 to +3 hours, winter and summer apart: the best must be 0."""
import io, json, sys, time, urllib.request, urllib.error, zipfile
from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
D = Path("/root/cache/outside"); D.mkdir(parents=True, exist_ok=True); END = pd.Timestamp("2026-08-31 23:59"); COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split(); NY = "America/New_York"
HOURLY = {"SP": "ES=F", "nasdaq": "NQ=F", "notes": "ZN=F", "gold": "GC=F", "oil": "CL=F", "dollar": "DX-Y.NYB", "VIX": "^VIX"}; HALF = ["2022-11-25", "2023-07-03", "2023-11-24", "2024-07-03", "2024-11-29", "2024-12-24", "2025-07-03", "2025-11-28", "2025-12-24"]
def get(u, wait=2):
    for i in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            err = e
        except Exception as e: err = e
        time.sleep(wait * 2 ** i)
    raise err
def month(a):
    s, m = a; b = get(f"https://data.binance.vision/data/spot/monthly/klines/{s}/30m/{s}-30m-{m}.zip")
    if b is None: return s, None
    z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), header=None, usecols=[0, 4]).astype(float); t = x[0].where(x[0] < 1e14, x[0] / 1000); return s, pd.Series(x[4].to_numpy(), pd.to_datetime(t, unit="ms").dt.round("s") + pd.Timedelta("30min"))
def coins():
    S = {c + "USDT": c for c in COINS} | {"EURUSDT": "euro", "PAXGUSDT": "paxg"}; jobs = [(s, m) for s in S for m in pd.period_range("2021-11", "2026-08", freq="M")]
    with ThreadPoolExecutor(24) as ex: got = list(ex.map(month, jobs))
    o = pd.DataFrame({n: pd.concat([x for k, x in got if k == s and x is not None]).groupby(level=0).last() for s, n in S.items()})[:END]; o = o.reindex(pd.date_range(o.index[0], o.index[-1], freq="30min")); o.to_pickle(D / "coins.pkl"); print(o.shape, o.index[0], o.index[-1], "months without a file:", {n: k for s, n in S.items() if (k := sum(x is None for z, x in got if z == s))})
def yahoo(s, iv, a):
    p, q = int(pd.Timestamp(a).timestamp()), int(pd.Timestamp("2026-08-31 23:59").timestamp()); x = json.loads(get(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.request.quote(s)}?interval={iv}&period1={p}&period2={q}", 8))["chart"]["result"][0]; k = x["indicators"]["quote"][0]; time.sleep(6)
    return pd.DataFrame({"open": k["open"], "close": k["close"]}, pd.to_datetime(x["timestamp"], unit="s"), dtype=float)
def markets():
    H = {}
    for n, s in HOURLY.items(): x = yahoo(s, "1h", "2024-12-26").close.dropna(); x.index = (x.index + pd.Timedelta("1s")).ceil("h"); H[n] = x.groupby(level=0).last()
    h = pd.DataFrame(H)[:END]; h.to_pickle(D / "hourly.pkl"); d = yahoo("SPY", "1d", "2021-12-01"); day = d.index.tz_localize("UTC").tz_convert(NY).normalize().tz_localize(None); at = lambda t: pd.DatetimeIndex((day + pd.to_timedelta(t)).tz_localize(NY).tz_convert("UTC").tz_localize(None))
    d["day"], d["open_at"], d["close_at"] = day, at("09:30:00"), at(["13:00:00" if str(x.date()) in HALF else "16:00:00" for x in day]); d = d[d.day < "2026-09-01"].reset_index(drop=True); d.to_pickle(D / "spy.pkl"); print(h.shape, h.index[0], h.index[-1], h.notna().sum().to_dict(), "\nSPY days", len(d), d.day.min(), d.day.max())
def clock():
    C, h = pd.read_pickle(D / "coins.pkl"), pd.read_pickle(D / "hourly.pkl"); a = C[COINS].pct_change(fill_method=None).mean(axis=1); A = C[COINS][C.index.minute == 0].pct_change(fill_method=None).mean(axis=1); r = h.pct_change(fill_method=None)
    for t, what in (("2025-04-09 17:18", "tariffs paused, 13:18 New York"), ("2025-04-07 14:10", "false news of a pause, 10:10 New York"), ("2025-10-10 14:57", "tariffs on China, 10:57 New York")):
        e = pd.Timestamp(t).ceil("h"); i = pd.date_range(e - pd.Timedelta("2h"), e + pd.Timedelta("2h"), freq="h"); print(f"\n{t} UTC, {what}: must move in the hour ending {e.hour}:00\n", pd.DataFrame({"S&P %": 100 * r.SP.reindex(i), "coins %": 100 * A.reindex(i)}).round(2).T.to_string())
    ny = r.index.tz_localize("UTC").tz_convert(NY); summer = np.array([x.utcoffset().total_seconds() == -14400 for x in ny]); print("\nlink of the coins' hour with the outside hour k hours later (0 must win):")
    for n in r: print(n, {w: [round(A.reindex(r.index[m] - pd.Timedelta(hours=k)).reset_index(drop=True).corr(r[n][m].reset_index(drop=True)), 2) for k in range(-3, 4)] for w, m in (("winter", ~summer), ("summer", summer))})
    e, u = np.log(C.euro[C.index.minute == 0]).diff(), -r.dollar; print("Binance's euro against the dollar index, same shifts:", [round(e.reindex(u.index - pd.Timedelta(hours=k)).reset_index(drop=True).corr(u.reset_index(drop=True)), 2) for k in range(-3, 4)])
    s = pd.read_pickle(D / "spy.pkl"); x = h.SP.reindex(s.close_at).to_numpy() / h.SP.reindex(s.open_at.dt.ceil("h")).to_numpy() - 1; y = (s.close / s.open - 1).to_numpy(); ok = np.isfinite(x) & np.isfinite(y); print("SPY's day (open to close) against the future's 10:00 to 16:00:", round(np.corrcoef(x[ok], y[ok])[0, 1], 3), "on", ok.sum(), "days")
    cal = pd.read_csv(Path(__file__).resolve().parent.parent / "events/share/calendar.csv", parse_dates=["utc"]); m = cal[(cal.kind == "cpi") & (cal.utc >= "2022") & (cal.utc <= END)].utc; v = a.abs(); print("inflation figures: average size of the coins' half hour, bps, from 60 minutes before to 90 after (the one that starts at the figure is third):", [round(1e4 * float(v.reindex(m + pd.Timedelta(minutes=30 * k)).mean()), 1) for k in range(-1, 4)])
if __name__ == "__main__": {"coins": coins, "markets": markets, "clock": clock}[sys.argv[1]]()
