"""What the average coin did, month by month, 2018 to 2024 (RUN.md).   /root/venv/bin/python -W ignore elsewhere/coin_months.py   -> tables/coin_months.json
Why this can't leak: a month's coins are chosen on the 30 days before it; the month's kind is known only after it: a label to read results by, never a signal."""
import io, json, os, re, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
os.environ.setdefault("STUDY_CACHE", "/root/study_cache"); HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "events"), str(HERE.parent), str(HERE.parents[1])]
import numpy as np, pandas as pd, prices as P, cross_section_wide as CW
from fetch_binance_daily import ls
F = Path("/root/elsewhere/spot.pkl"); FINAL = {"ICP", "CVX", "QNT", "MANA"}
def fetch():
    EX = ThreadPoolExecutor(32); L = [p.split("/")[-2] for p in ls("data/spot/monthly/klines/", "/")]; L = [p for p in L if re.fullmatch(r"[A-Z0-9]+USDT", p) and p[:-4] not in FINAL and CW.ok(p)]
    K = dict(zip(L, EX.map(lambda p: [k for k in ls(f"data/spot/monthly/klines/{p}/1d/") if k.endswith(".zip") and k[-11:-4] <= "2024-12"], L))); J = [(p, k) for p, ks in K.items() for k in ks]; print(len(L), "pairs", len(J), "files", flush=True)
    def one(a): b = P._z("https://data.binance.vision/" + a[1]); assert b, a; z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None); return a[0], d[pd.to_numeric(d[0], errors="coerce").notna()][[0, 4, 7]].astype(float).to_numpy()
    R = {}; [R.setdefault(p, []).append(x) for p, x in EX.map(one, J)]; C, V = {}, {}
    for p, x in R.items(): x = np.concatenate(x); t = pd.to_datetime(np.where(x[:, 0] > 1e14, x[:, 0] / 1000, x[:, 0]).astype("int64"), unit="ms"); d = pd.DataFrame({"c": x[:, 1], "v": x[:, 2]}, t); d = d[~d.index.duplicated()].sort_index(); d = d[d.v > 0]; C[p], V[p] = d.c, d.v
    pd.to_pickle({"C": pd.DataFrame(C).asfreq("D"), "V": pd.DataFrame(V).asfreq("D")}, F)
def make():
    q = pd.read_pickle(F); sys.path.insert(0, str(HERE.parent / "later")); import exchanges as EX; q = EX.mend({"close": q["C"], "value": q["V"]}, "spot"); C, V = q["close"], q["value"]; assert C.index.max() <= pd.Timestamp("2024-12-31"); D = pd.Timedelta("1D"); first = C.apply(pd.Series.first_valid_index); out = {}
    for m in pd.date_range("2018-01-01", "2024-12-01", freq="MS"):
        v = V[m - 30 * D:m - D]; ok = [p for p in C if first[p] <= m - 90 * D and v[p].notna().sum() >= 20 and pd.notna(C.at[m - D, p])]; top = v[ok].sum().sort_values(ascending=False).index[:25]; r, stop = {}, []
        for p in top:
            s = C.loc[m - D:m + pd.offsets.MonthEnd(0), p]; g = s.isna().astype(int); hole = g.rolling(3).sum() >= 3
            if hole.any(): s = s[:hole.idxmax()]; stop.append(p)
            r[p] = float(s.dropna().iloc[-1] / s.iloc[0] - 1)
        a = float(np.mean(list(r.values()))); out[str(m.date())[:7]] = {"average, %": round(100 * a, 1), "kind": "falling" if a < -.05 else "rising" if a > .05 else "flat", "coins": len(r), "stopped": stop}
    (HERE / "tables/coin_months.json").write_text(json.dumps(out, indent=0) + "\n"); d = pd.DataFrame(out).T; print(d.groupby([d.index.str[:4], "kind"]).size().unstack(fill_value=0)); print(d.kind.value_counts().to_dict(), "| under their start:", int((d["average, %"] < 0).sum()), "| 2022-24 under:", int((d.loc["2022-01":, "average, %"] < 0).sum()), "| fewest coins", d.coins.min()); print({k: v["stopped"] for k, v in out.items() if v["stopped"]})
if __name__ == "__main__": (F.exists() or fetch()); make()
