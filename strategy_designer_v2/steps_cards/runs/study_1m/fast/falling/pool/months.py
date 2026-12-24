"""Direction 25: the kind of each month, fixed in BRIEFS.md.   VENV_PYTHON months.py   -> tables/months.csv
Month's move = the average, over the 25 coins most traded in the 30 days before the month (Binance USDT pairs, dead ones in, listed 90 days, without the 4 final coins, dollars, currencies, gold, wrapped and leveraged tokens), of close at its end / close at its start - 1; a coin
removed during the month counts to its last price. Before 2018-01 (few pairs): the research coins on Kraken. FALLING under -5 %, FLAT within 5 % either way, RISING over 5 %. Known only when the month is over: it describes, it never trades."""
import os, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parents[1]), str(HERE.parents[2])]; os.environ.setdefault("STUDY_CACHE", "/root/study_cache")
def months():
    f = HERE / "tables/months.csv"
    if f.exists(): d = pd.read_csv(f, index_col=0, parse_dates=True); return d
    import fast, cross_section_wide as wide
    d = pd.read_pickle(Path(os.environ["STUDY_CACHE"]) / "binance_daily.pkl"); d = d[~d.duplicated(["day", "pair"])]; bad = {"ICPUSDT", "CVXUSDT", "QNTUSDT", "MANAUSDT"}; ps = [p for p in d.pair.unique() if wide.ok(p) and p not in bad]; d = d[d.pair.isin(ps)]; C, V = (d.pivot(index="day", columns="pair", values=k).asfreq("D") for k in ("close", "value")); v = V.rolling(30, min_periods=20).mean(); old = C.notna().cumsum() >= 90; out = {}
    K = pd.DataFrame({c: pd.read_csv(fast.cs.LOCAL / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"], index_col=0).close for c in fast.COINS if (fast.cs.LOCAL / f"kraken_{c}USD_1d.csv").exists()}); K.index = pd.to_datetime(K.index).tz_localize(None).normalize(); K = K[~K.index.duplicated()].asfreq("D"); K = K.where(K.notna().cumsum() > 90)
    for m in pd.period_range("2016-01", "2026-08", freq="M"):
        s, e = m.start_time - pd.Timedelta("1D"), m.end_time.normalize(); P = K if m < pd.Period("2018-01") else C
        cs = P.columns[P.loc[s].notna()] if P is K else v.loc[s].where(old.loc[s] & C.loc[s].notna()).nlargest(25).index; x = P[cs].loc[s:e].ffill(); r = x.iloc[-1] / x.iloc[0] - 1; out[m.start_time] = (round(float(r.mean()), 4), len(cs))
    d = pd.DataFrame(out, index=["move", "coins"]).T; d["kind"] = np.where(d.move < -.05, "falling", np.where(d.move > .05, "rising", "flat")); d.to_csv(f); return d
if __name__ == "__main__":
    d = months(); print(d.groupby([d.index.year, "kind"]).size().unstack().fillna(0).astype(int).to_string()); print(d["2022":"2024"].kind.value_counts().to_dict(), "under 0 in 2022-24:", int((d["2022":"2024"].move < 0).sum()))
