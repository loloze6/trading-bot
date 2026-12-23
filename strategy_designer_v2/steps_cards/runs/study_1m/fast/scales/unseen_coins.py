"""The rule that passed, on coins it has never seen, and what it hangs on. Days to 2021-12-31 only.
  VENV_PYTHON unseen_coins.py fetch | test | judge | hangs     -> unseen_coins.json, hangs_on.json
The rule (together.py, "B own part, past 16 h, held 16 h, far only"), called OWN16 here, unchanged: each hour, z = a coin's move over 16 h in its usual moves (100 h) minus the coins'
average z; only where |z| > 1, cut at 2, halved; the last 16 decisions averaged; minus the coins' average position, so no net market.
It was found on 25 coins that are all alive in 2026 and picked among 166 tries. Coins outside these 25 are the best test left that does not use 2022 on.
RULES, written before any result of this file (2026-12-24 Paris):
- `judge`: hourly closes of every USDT pair Binance spot ever listed to 2021, dead ones included; without the 25 coins, without the 4 final coins (never fetched), without dollars,
  other currencies, gold, wrapped coins and leveraged tokens (names of cross_section_wide.py). Each day the 50 most traded over the 30 days before, listed 90 days.
  Same rule, not one number changed; the average is over these 50. 9.5 bps a dollar traded and the usual funding where none is on file; 15 bps beside (thinner coins).
- HOLDS if t after 9.5 bps is at least 2.0 and it earns one bar late, and before costs in 3 of the 4 years 2018-2021. If not: OWN16 is not sent as a final candidate as it is.
- `hangs` (on the 25, Kraken spot): shown, and it must keep t at least 2.5 without any one coin, and without its 10 best days; both sides (coins over, coins under the average) shown
  before costs; 20 draws with the coins' z exchanged at random within the hour, the same exchange for a whole day: their average must be under 0 after costs.
- Expected: t about 2 on the other coins; hurt but alive without its best coin; the long side stronger.
- Counted as 1 variant (167).
Why this can't leak: the 50 are chosen on the days before; z uses closed hours; positions earn from the next hour; nothing after 2021-12 is fetched."""
import io, json, sys, warnings, zipfile, urllib.request, urllib.error, time; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import os; os.environ.setdefault("STUDY_CACHE", str(Path.home() / "binance_1h_all"))
import patterns as P, together as T
from patterns import candles, fast
HERE = Path(__file__).resolve().parent; import fetch_binance_daily as fb, cross_section_wide as wide
FINAL = {"ICP", "CVX", "QNT", "MANA"}; DIR = Path.home() / "binance_1h_all"
def month(k):
    for i in range(5):
        try: b = urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/{k}", headers={"User-Agent": "research-client"}), timeout=60).read(); break
        except Exception as e: err = e; time.sleep(2 ** i)
    else: raise err
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float)
    return k.split("/")[4][:-4], pd.DataFrame({"close": d[4].to_numpy(), "value": d[7].to_numpy()}, pd.to_datetime(d[0].astype("int64"), unit="ms"))
def fetch():
    DIR.mkdir(exist_ok=True); pairs = [p.split("/")[-2] for p in fb.ls("data/spot/monthly/klines/", "/")]; out = FINAL | set(fast.COINS)
    pairs = [p for p in pairs if p.endswith("USDT") and p.isascii() and wide.ok(p) and p[:-4] not in out]
    with ThreadPoolExecutor(32) as ex:
        keys = [k for ks in ex.map(lambda p: fb.ls(f"data/spot/monthly/klines/{p}/1h/"), pairs) for k in ks if k.endswith(".zip") and k[-11:-4] <= "2021-12"]; print(len(keys), "months", flush=True); got = list(ex.map(month, keys))
    D = {}
    for c, d in got: D.setdefault(c, []).append(d)
    for f in ("close", "value"): pd.DataFrame({c: (lambda x: x[~x.index.duplicated()])(pd.concat(v).sort_index())[f] for c, v in D.items()}).asfreq("h")[:"2021-12-31 23:00"].to_pickle(DIR / f"{f}.pkl")
    print(len(D), "coins")
def own16(C, member=None, mix=None, L=16, K=16):
    r = C.pct_change(fill_method=None); u = r.rolling(100, min_periods=80).std(); u = u.where(u > 0); z = (C / C.shift(L) - 1) / (u * L ** .5)
    if member is not None: z = z.where(member)
    if mix is not None: z = mix(z)
    z = T.rows(z.sub(z.mean(axis=1), axis=0), z.count(axis=1).ge(5)); q = (z.clip(-2, 2) / 2).where(z.abs() > 1, 0).fillna(0).rolling(K, min_periods=1).mean(); return T.neutral(q, C) if member is None else T.neutral(q.where(member), C.where(member)).where(C.notna()).fillna(0).where(C.notna())
def member(C, V):
    v = V.resample("D").sum().rolling(30, min_periods=25).mean().shift(1); old = C.notna().cumsum() > 2160; v = v.reindex(C.index.normalize()).set_axis(C.index).where(old & C.notna()); return v.rank(axis=1, ascending=False) <= 50
def days(p, C, n=None, late=0, cost=fast.COST, parts=False):
    h, r, g, c, f, t, m = fast.run(p, {"close": C, "bar": "1h", "from": None}, late, cost); n = m if n is None else n.replace(0, np.nan); s = lambda x: x.sum(axis=1).div(n).fillna(0).resample("D").sum(); d = s(g) - s(c) - s(f); on = d.ne(0).idxmax()
    return (d[on:], s(g)[on:], g, h, t) if parts else d[on:]
tt = lambda d: round(float(d.mean() / d.std() * len(d) ** .5), 2)
def show(p, C, n=None):
    d, g, G, h, t = days(p, C, n, parts=True); yr = lambda x: {int(y): fast.sh(v) for y, v in x.groupby(x.index.year) if len(v) > 30}; L = days(p, C, n, 1)
    return {"days": len(d), "sharpe": fast.sh(d), "t": tt(d), "late sharpe": fast.sh(L), "late t": tt(L), "t at 15 bps": tt(days(p, C, n, 0, 15e-4)), "per dollar traded, bps": round(1e4 * float(G.sum().sum() / t.sum().sum()), 1), "sharpe before costs, by year": yr(g), "after, by year": yr(d), "over the average, bps an hour held": round(1e4 * float(G[h > 0].sum().sum() / h[h > 0].sum().sum()), 2), "under it": round(1e4 * float(G[h < 0].sum().sum() / -h[h < 0].sum().sum()), 2)}
def draw(i):
    C = fast.panel("1h")["close"]; rng = np.random.default_rng(i)
    def mix(z):
        a = z.to_numpy(copy=True); day = z.index.normalize().asi8
        for k in np.unique(day): m = np.flatnonzero(day == k); live = np.flatnonzero(np.isfinite(a[m]).all(axis=0)); a[np.ix_(m, live)] = a[np.ix_(m, rng.permutation(live))]
        return pd.DataFrame(a, z.index, z.columns)
    return tt(days(own16(C, mix=mix), C))
def less(c): C = fast.panel("1h", coins=[x for x in fast.COINS if x != c])["close"]; return c, tt(days(own16(C), C))
if __name__ == "__main__":
    a = sys.argv[1]
    if a == "fetch": fetch(); sys.exit()
    if a in ("judge", "test"): C, V = (pd.read_pickle(DIR / f"{f}.pkl").astype(float) for f in ("close", "value")); M = member(C, V)
    if a == "test":
        K = fast.panel("1h")["close"]; same = T.make(fast.panel("1h"))["B own part, past 16 h, held 16 h, far only"]; assert np.allclose(own16(K).fillna(9), same.fillna(9)); print("the same rule as in together.py")
        z = pd.Timestamp("2020-07-10 05:00"); rng = np.random.default_rng(0); D, W = C.copy(), V.copy(); D[z + pd.Timedelta("1h"):] *= rng.uniform(.8, 1.2, D[z + pd.Timedelta("1h"):].shape); W[z + pd.Timedelta("1h"):] *= rng.uniform(.1, 9, W[z + pd.Timedelta("1h"):].shape)
        assert np.allclose(own16(C, M)[:z].fillna(9), own16(D, member(D, W))[:z].fillna(9)); print("the future changes nothing before it"); assert not (FINAL | set(fast.COINS)) & set(C); print("none of the 25 coins or the 4 final ones:", C.shape[1], "coins"); sys.exit()
    if a == "judge":
        p = own16(C, M); n = M.sum(axis=1); o = show(p, C, n); o["coins a day"] = {int(y): round(float(v.mean()), 1) for y, v in n.groupby(n.index.year)}; o["coins whose bars stop before the end"] = int((C.apply(pd.Series.last_valid_index) < C.index[-1]).sum())
        bot = pd.read_csv(fast.HERE / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; k = pd.concat({"b": bot, "x": days(p, C, n)}, axis=1).dropna(); u = (k / k.rolling(90, min_periods=60).std().shift(1)).dropna(); o["beside the bot"] = [fast.sh(u.b), fast.sh(.75 * u.b + .25 * u.x)]
        o["HOLDS"] = bool(o["t"] >= 2 and o["late sharpe"] > 0 and sum((o["sharpe before costs, by year"].get(y) or 0) > 0 for y in range(2018, 2022)) >= 3); f = "unseen_coins.json"
    if a == "hangs":
        C = fast.panel("1h")["close"]; p = own16(C); o = show(p, C); d = days(p, C)
        with ProcessPoolExecutor(4) as ex: R = list(ex.map(draw, range(20))); W = dict(ex.map(less, fast.COINS))
        o["t without its 10 best days"] = tt(d.drop(d.nlargest(10).index)); o["t without each coin"] = dict(sorted(W.items(), key=lambda x: x[1])); o["t with the coins exchanged at random, 20 draws"] = sorted(R); o["KEEPS"] = bool(min(W.values()) >= 2.5 and o["t without its 10 best days"] >= 2.5 and np.mean(R) < 0); f = "hangs_on.json"
    print(json.dumps(o, indent=1)); (HERE / f).write_text(json.dumps(o, indent=1) + "\n")
