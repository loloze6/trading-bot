"""The study's question for checker C: at_the_time.py's list, kept to the coins with a Binance dollar perpetual OPEN at that hour. A check, not a variant; nothing taught again.
  VENV_PYTHON perpetual.py      -> tables/perpetual.json     (opening and closing hours kept in LEARN_CACHE/perpetual.json)
A perpetual is open from its first to its last candle in Binance's public archive (futures/um, 1 hour, to 2021-12), under the coin's name or 1000 x the coin. Counts, dates and spot prices only: the
positions still earn spot's closes, as in at_the_time.py; 9.5 bps, funding. Money: equal parts over the coins that can be traded that hour.
The rows: all = no condition, on the same days; open = traded only while its perpetual is open; none = the list's coins without one (what a perpetual bot could not have had).
WRITTEN BEFORE: it stands if `open` has Sharpe at least 0.5 and still earns one hour late. EXPECTED: close to `all`, most of the list having a perpetual by mid-2020.
Why this can't leak: a perpetual counts from its first candle's hour on; archive files after 2021-12 are not asked for."""
import io, json, zipfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
import walk as W, signals as S, fast, at_the_time as A, fetch_hours as F
def span(c):
    for p in (c, "1000" + c):
        k = [x for x in F.fb.ls(f"data/futures/um/monthly/klines/{p}USDT/1h/") if x.endswith(".zip") and x[-11:-4] <= "2021-12"]
        if not k: continue
        def ends(x): z = zipfile.ZipFile(io.BytesIO(F.fb.get(f"https://data.binance.vision/{x}"))); t = pd.to_numeric(pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0])[0], errors="coerce").dropna(); return pd.to_datetime([t.min(), t.max()], unit="ms")
        return c, [str(ends(min(k))[0]), str(ends(max(k))[1])]
    return c, None
if __name__ == "__main__":
    M = A.listed(); keep = [c for c in M if M[c].any()]; f = S.CACHE / "perpetual.json"
    if not f.exists():
        with ThreadPoolExecutor(16) as ex: f.write_text(json.dumps(dict(ex.map(span, keep))))
    P = json.loads(f.read_text()); has = pd.DataFrame(False, M.index, M.columns)
    for c, e in P.items():
        if e: has.loc[e[0]:e[1], c] = True
    first = min(e[0] for e in P.values() if e); start = pd.Timestamp("2020-01-01"); out = {"coins ever on the list": len(keep), "of them, a perpetual by 2021-12": sum(e is not None for e in P.values()), "first perpetual in the archive": first, "judged from": str(start.date())}
    L = M[start:]; n = (M & has)[start:]; out["of the list, with a perpetual open, of 100"] = {str(k)[:10]: round(100 * float(v)) for k, v in (n.sum(axis=1) / L.sum(axis=1)).resample("QS").mean().items()}
    for k in ("list", "unseen"):
        z = pd.read_pickle(S.CACHE / f"time_{k}.pkl"); C = pd.DataFrame({c: pd.read_pickle(S.CACHE / "hours" / f"{c}.pkl")["close"] for c in z["way"]}).reindex(z["way"].index).ffill(limit=6); s = np.log(C).diff().rolling(720, min_periods=480).std().clip(lower=1e-4); g = z["size"] * z["way"] * s * 2; h = has.reindex(columns=C.columns, fill_value=False); A.A = str(start.date())
        for nm, m in (("all", z["trade"]), ("open", z["trade"] & h), ("none", z["trade"] & ~h)):
            m = m & (m.index >= start)[:, None]; r = A.judge(W.rule(g.where(m)), C, m); out[f"{k}, {nm}"] = {a: r[a] for a in ("sharpe", "t", "one hour late", "at 15 bps", "at 20 bps", "by year", "bps a dollar traded", "coins traded")}
    (W.RES / "perpetual.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1)); print({c: e for c, e in P.items() if e is None})
