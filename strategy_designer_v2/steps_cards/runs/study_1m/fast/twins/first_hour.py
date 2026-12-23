"""Twins: what the first hour after a 24-hour gap of 3 usual gaps holds, minute by minute.   VENV_PYTHON -W ignore twins/first_hour.py
Written before the result (2026-12-24). Cases: the OPENING of a bet of break_it.py (d) (price step 5 bps or less; the first hour of a case, not its repeats), the coin's own side.
Minutes: Binance's one-minute candles of that coin and day (public archive, days to 2021-12-31 only), the pair wide() uses.
Shown, bps in the bet's direction, average of cases and t on day averages: from the case's close to 1, 2, 5, 15, 30, 60 minutes after; and from each of these to the close 24 hours after.
READING: a last-trade BOUNCE is over in 1 or 2 minutes. If more than half of the first hour's gain comes in the first 2 minutes, it is a bounce or out of reach; if the gain
from minute 5 on still passes 19 bps (two sides) with t 3.3, there is a real return to hand to directions 3 and 5. 6 delays = 6 variants (89 in all).
It changes nothing for the bot's 25 coins, where the same bet loses.
Why this can't leak: the case is known at the hour's close (last minute); the entry is the close of a later minute."""
import io, zipfile
from concurrent.futures import ThreadPoolExecutor
from break_it import *
os.environ.setdefault("STUDY_CACHE", str(CACHE)); from fetch_binance_daily import get
def day(c, q, d):
    f = CACHE / "min" / f"{c}{q}_{d}.npy"
    if f.exists(): return np.load(f)
    if d >= "2022": return np.full(1440, np.nan)
    o = np.full(1440, np.nan)
    try:
        z = zipfile.ZipFile(io.BytesIO(get(f"https://data.binance.vision/data/spot/daily/klines/{c}{q}/1m/{c}{q}-1m-{d}.zip"))); x = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 4]); x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float); m = ((x[0] // 60000) % 1440).astype(int); o[m] = x[4]
    except Exception as e: return None
    import threading; h = f.with_name(f"{f.stem}.{threading.get_ident()}.tmp.npy"); np.save(h, o); h.rename(f); return o      # whole or not at all: several threads want BTC
if __name__ == "__main__":

    (CACHE / "min").mkdir(exist_ok=True); C, V = data("wide"); R = renewals(C, 3, 1); st = steps(R); ls = restricted(C, V, R, {T: {c for c, s in d.items() if s <= 5e-4} for T, d in st.items()}); P = positions(C, ls, hedge=None)
    n = (P != P.shift()) & (P != 0); ev = [(t, c, P.at[t, c]) for t, c in n.stack()[lambda x: x].index]; U = pd.read_pickle(CACHE / "hourly_USDT.pkl")["close"]; print("cases", len(ev), flush=True)
    def one_case(x):
        t, c, w = x; b = c.split("_")[0]; s = U[b].first_valid_index() if b in U else None; q = "USDT" if s is not None and t >= s else "BTC"; t1 = t + pd.Timedelta("1h"); a = []
        for d in (t, t1, t1 + pd.Timedelta("1D")):
            y = day(b, q, str(d.date()))
            if y is None: return None
            if q == "BTC":
                k = day("BTC", "USDT", str(d.date()))
                if k is None: return None
                y = pd.Series(y).ffill().to_numpy() * pd.Series(k).ffill().to_numpy()
            a.append(pd.Series(y).ffill().to_numpy())
        i0 = t1.hour * 60 + 1440 * (t1.date() != t.date()) - 1; z = np.concatenate([a[0]] + ([a[1]] if t1.date() != t.date() else []) + [a[2]]); g = lambda m: z[i0 + m]; e = g(1440)
        return [t.normalize(), t.year] + [w * (g(m) / g(0) - 1) * 1e4 for m in (1, 2, 5, 15, 30, 60)] + [w * (e / g(m) - 1) * 1e4 for m in (0, 1, 2, 5, 15, 30, 60)]
    day("BTC", "USDT", "2019-01-01")
    with ThreadPoolExecutor(32) as ex: got = list(ex.map(one_case, ev))
    A = pd.DataFrame([x for x in got if x], columns=["day", "year"] + [f"to {m}" for m in (1, 2, 5, 15, 30, 60)] + [f"24 h from {m}" for m in (0, 1, 2, 5, 15, 30, 60)]).dropna(); print("cases with their minutes", len(A), "of", len(ev))
    out = {k: {"bps": round(A[k].mean(), 1), "t": tt(A[k], A.day, 1), "after 19, t": tt(A[k] - 19, A.day, 1) if "from" in k else None, "middle": round(A[k].median(), 1), "by year": A.groupby("year")[k].mean().round(0).to_dict()} for k in A.columns[2:]}
    print(pd.DataFrame(out).T.to_string()); (HERE / "first_hour.json").write_text(json.dumps({"cases": len(A), "of": len(ev), **out}, indent=1) + "\n")
