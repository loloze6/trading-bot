"""List (c), the settled coins: among the 25 of list (a) in each of the 4 quarters before, and alive at the start (RUN.md, rule written before).   /root/venv/bin/python -W ignore moving/settled.py   -> tables/settled.json
The lists of 2021 are made as lists.py does, from Binance's daily candles of every dollar perpetual (its hourly table starts in 2021-06); 2022-Q1, made both ways, must agree.
Why this can't leak: a quarter's list uses only lists and trades of the quarters before."""
import io, json, re, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
import lists as S; HERE = S.HERE; sys.path.insert(0, str(HERE.parent / "events"))
def values():
    import prices as P; from fetch_binance_daily import ls; import fetch_perps as FP, cross_section_wide as CW; EX = ThreadPoolExecutor(32)
    L = [p.split("/")[-2] for p in ls("data/futures/um/monthly/klines/", "/")]; L = [p for p in L if re.fullmatch(r"[A-Z0-9]+USDT", p) and p not in FP.NEVER and p not in S.U.NOT and CW.ok(p)]
    K = dict(zip(L, EX.map(lambda p: [k for k in ls(f"data/futures/um/monthly/klines/{p}/1d/") if k.endswith(".zip") and k[-11:-4] <= "2021-12"], L))); J = [(p, k) for p, ks in K.items() for k in ks]
    def one(a): b = P._z("https://data.binance.vision/" + a[1]); assert b, a; z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float); return pd.Series(d[7].to_numpy(), pd.to_datetime(d[0].astype("int64"), unit="ms"), name=a[0])
    R = {}; [R.setdefault(s.name, []).append(s) for s in EX.map(one, J)]; v = pd.DataFrame({p: pd.concat(x).groupby(level=0).last() for p, x in R.items()}).asfreq("D"); print(v.shape, v.index[0].date(), v.index[-1].date(), "days absent for all", int(v.isna().all(axis=1).sum())); return v
def make():
    v = values(); first = v.apply(pd.Series.first_valid_index); D = pd.Timedelta("1D"); X = {}
    for q in pd.date_range("2021-01-01", "2022-01-01", freq="QS"): s = v[q - pd.DateOffset(months=3):q - D].sum(); s = s[(first[s.index] <= q - 90 * D) & (v.loc[q - D, s.index] > 0)].sort_values(ascending=False); X[str(q.date())] = list(s.index[:25])
    A = json.loads((HERE / "tables/lists.json").read_text())["a"]; print("2022-Q1 both ways:", "same" if X["2022-01-01"] == A["2022-01-01"] else (set(X["2022-01-01"]) ^ set(A["2022-01-01"]), "order differs" if set(X["2022-01-01"]) == set(A["2022-01-01"]) else "")); H = {k: x for k, x in X.items() if k < "2022"} | A
    w = S.U.load()["value"]; alive = lambda p, q: p in w and w.loc[q - D:q - pd.Timedelta("1h"), p].sum() > 0; Q = sorted(H); C = {}
    for i, q in enumerate(Q):
        if q >= "2022": C[q] = [p for p in H[Q[i - 1]] if all(p in H[Q[i - j]] for j in (2, 3, 4)) and alive(p, pd.Timestamp(q))]
    return {"lists of 2021": {k: x for k, x in X.items() if k < "2022"}, "c": C}
if __name__ == "__main__":
    o = make(); (HERE / "tables/settled.json").write_text(json.dumps(o, indent=1) + "\n"); import bot_moving as m; J = json.loads(m.JOBS.read_text()); have = m.member("a") | m.member("b") | m.member("fixed"); A = m.lists()["a"]
    for q, l in o["c"].items(): b = [m.base(p) for p in l]; print(q, len(b), "ours", sum(c in m.OURS for c in b), "| others", [c for c in b if c not in m.OURS], "| not in (a) now", [c for c in b if c not in A[q]], "| no price file", [c for c in b if c not in have])
