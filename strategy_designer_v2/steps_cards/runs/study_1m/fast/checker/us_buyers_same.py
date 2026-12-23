"""us_buyers, after their code was opened: where my series and theirs part.  CACHE=DIR VENV_PYTHON us_buyers_same.py -> us_buyers_same.json       To 2021 only."""
import json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import us_buyers as U
def market(fill, start, simple=True):
    I = pd.date_range("2016-01-01", "2021-12-31 23:00", freq="h"); g = U.G; b, e = (g(n).reindex(I).where(I >= pd.Timestamp(start)) for n in ("cb_BTC", "cb_ETH")); q = pd.read_pickle(U.CACHE / "15m/BTC.pkl").close; q = q[q.index.minute == 45]; q.index = q.index.floor("h"); d = g("drb_BTC"); d.index = d.index - pd.Timedelta(hours=1); k = {c: U.kraken(c).reindex(I) for c in ("BTC", "ETH")}
    if fill: k = {c: s.ffill() for c, s in k.items()}
    return U.z(pd.concat([U.z((a / r.reindex(I) - 1).rolling(4).mean()) for a, r in ((b, k["BTC"]), (b, g("bfx_BTC")), (b, q), (b, d), (e, k["ETH"]))], axis=1).mean(axis=1))
if __name__ == "__main__":
    C = U.closes("1h"); R, F = U.book(C); theirs = pd.read_csv("../premium/avg24_long_daily.csv", index_col=0, parse_dates=True).iloc[:, 0]; zt = pd.read_csv("../premium/share/us_gap_1h.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; a = "2017-02-10"; out = {}; my = {}
    for n, (f, s) in {"Kraken's old price kept in its empty hours, Coinbase from 2017 (theirs)": (True, "2017-01-01"), "the same, Coinbase from 2016": (True, "2016-01-01"), "an empty hour gives no gap, Coinbase from 2017": (False, "2017-01-01")}.items():
        A = market(f, s); my[n] = A; w = U.hold(A); d = U.day(U.gain(w, R, F))[a:]; j = pd.concat([A, zt], axis=1).dropna(); out[n] = U.show(w, R, F, a) | {"late t": U.show(w, R, F, a, late=1)["t"], "2018 on, t": U.show(w, R, F, "2018-01-01")["t"], "correlation with their days": round(float(d.corr(theirs)), 4), "largest gap in z": round(float((j.iloc[:, 0] - j.iloc[:, 1]).abs().max()), 3), "hours with z over 2, mine, theirs, both": [int((j.iloc[:, 0] > 2).sum()), int((j.iloc[:, 1] > 2).sum()), int(((j > 2).all(axis=1)).sum())]}; print(n, out[n])
    hz = U.hold(zt.reindex(R.index)); out["their own shared z, my account"] = U.show(hz, R, F, a) | {"correlation": round(float(U.day(U.gain(hz, R, F))[a:].corr(theirs)), 4)}; print(out["their own shared z, my account"])
    K = U.kraken("BTC").reindex(R.index); out["empty hours of bitcoin on Kraken, % by year"] = {int(y): round(100 * float(v.mean()), 2) for y, v in K.isna().groupby(K.index.year)}; print(out["empty hours of bitcoin on Kraken, % by year"])
    j = pd.concat([my[next(iter(my))], zt], axis=1).dropna(); g = (j.iloc[:, 0] - j.iloc[:, 1]).abs(); print(g.groupby(g.index.year).agg(["median", "max"]), g.nlargest(4))
    U.Path(__file__).with_name("us_buyers_same.json").write_text(json.dumps(out, indent=1) + "\n")
