"""Twins, for the record (asked by the study session, 2026-12-24; no new try): how many of the candidate's bets were on a coin with a perpetual at that date?   VENV_PYTHON -W ignore twins/perpetual_then.py
Perpetual then = the bet is after the first funding rate Binance has on file for the coin's USDT perpetual. That archive starts in 2020-01, when the first perpetuals were some months old: 2019 is counted as none.
Dollar pair = the coin had a USDT pair on Binance spot at the bet; the others are priced by their BTC pair x BTCUSDT (fetch_hourly.py says it; my messages and the rule's words did not).
The gain: quantity bought once, 19 bps of cost, as `opening.py once`. Days to 2021-12-31 only: no later month is asked for."""
from opening import *
from fetch_binance_daily import ls as listing
C, G = setup(); Q = pd.read_pickle(CACHE / "quarter.pkl").ffill(limit=8); U = pd.read_pickle(CACHE / "hourly_USDT.pkl")["close"]; first = {}; all_ = sorted({c.split("_")[0] for g in "hjmk" for x in G[g].values() for c in x[0]})
def one(c):
    k = sorted(k for k in listing(f"data/futures/um/monthly/fundingRate/{c}USDT/") if k.endswith(".zip") and k[-11:-4] <= "2021-12")
    if not k: return c, None
    z = zipfile.ZipFile(io.BytesIO(get(f"https://data.binance.vision/{k[0]}"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None); t = pd.to_numeric(d[0], errors="coerce").dropna(); return c, pd.to_datetime(t.iloc[0], unit="ms")
with ThreadPoolExecutor(24) as ex: first = dict(ex.map(one, all_))
rows, tab = [], []
for g, n in (("h", "50 most traded"), ("j", "ranks 51 to 100"), ("m", "25 most traded at the time"), ("k", "the bot's 25")):
    p = openings(C, G[g], hold=1); b = p[p.index.minute == 45]["2017-12":].stack(); b = b[b != 0]; ix = Q.index; v = Q.to_numpy(); col = {c: i for i, c in enumerate(Q)}; T = b.index.get_level_values(0); N = [c.split("_")[0] for c in b.index.get_level_values(1)]; i = ix.get_indexer(T); j = np.array([col[c] for c in N]); w = b.to_numpy()
    A = pd.DataFrame({"t": T, "w": w, "perp": [first[c] is not None and t >= first[c] for t, c in zip(T, N)], "usd": [c in U and t >= U[c].first_valid_index() for t, c in zip(T, N)]})
    for late in (0, 1): A[f"x{late}"] = w * (v[np.minimum(i + 4 + late, len(v) - 1), j] / v[np.minimum(i + late, len(v) - 1), j] - 1) - 2 * fast.COST
    for y in [2018, 2019, 2020, 2021]: q = A[A.t.dt.year == y]; rows.append({"coins": n, "year": y, "bets": len(q), "dollar pair then, of 100": round(100 * q.usd.mean()), "perpetual then, of 100": round(100 * q.perp.mean()), "shorts with a perpetual, of 100": round(100 * q.perp[q.w < 0].mean())})
    for lab, m in (("all", A.t.notna()), ("dollar pair then", A.usd), ("perpetual then", A.perp)):
        r = {"coins": n, "bets on": lab, "bets": int(m.sum())}
        for late in (0, 1):
            d = A[m].groupby(A.t[m].dt.normalize())[f"x{late}"].sum().reindex(pd.date_range("2018" if lab != "perpetual then" else "2020", "2021-12-31")).fillna(0); r |= {("late: " if late else "") + k: z for k, z in (("bps a bet", round(1e4 * A[f"x{late}"][m].mean(), 1)), ("t", round(float(d.mean() / d.std() * len(d) ** .5), 2)), ("sharpe", fast.sh(d)))}
        tab.append(r)
R, S = pd.DataFrame(rows), pd.DataFrame(tab); print(R.to_string(index=False)); print(S.to_string(index=False)); R.to_csv(HERE / "perpetual_by_year.csv", index=False); S.to_csv(HERE / "perpetual_result.csv", index=False); print("first perpetual on file:", min(x for x in first.values() if x is not None))
