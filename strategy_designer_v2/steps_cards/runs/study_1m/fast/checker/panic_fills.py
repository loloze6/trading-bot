"""panic_worst15's own trades paid at the average price of the 1st, 2nd, 5th, 10th minute after the decision (Binance one-minute candles, own copy), against the close.
  CACHE=DIR VENV_PYTHON panic_fills.py fetch | read    -> panic_fills.json       Why this can't leak: positions fixed at the close; a fill reads only minutes after it; to 2021."""
import io, json, sys, urllib.error, urllib.request, warnings, zipfile; warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
import panic as P, panic_check as K
M = P.D.parent / "1m"; M.mkdir(exist_ok=True)
def trades():
    C = P.load(); w, on = K.rule(C); live = C.ffill().notna() & C[::-1].ffill()[::-1].notna(); p = w.where(C.notna()).ffill().fillna(0).where(live, 0); tr = p.diff().fillna(0); n = live.sum(axis=1).shift(-1).ffill()
    i, j = np.nonzero(tr.abs().to_numpy() > 1e-9); return C, w, on, pd.DataFrame({"t": tr.index[i] + pd.Timedelta(minutes=15), "coin": tr.columns[j], "dq": tr.to_numpy()[i, j], "ref": C.ffill().to_numpy()[i, j], "n": n.to_numpy()[i], "in": on.to_numpy()[i]})
def get(a):
    c, d = a; f = M / f"{c}_{d}.pkl"
    if f.exists() or d >= "2022": return
    s = "BCC" if c == "BCH" and d < "2019-11-28" else c
    for k in range(4):
        try: z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/spot/daily/klines/{s}USDT/1m/{s}USDT-1m-{d}.zip", headers={"User-Agent": "research-client"}), timeout=60).read())); break
        except urllib.error.HTTPError as e:
            if e.code == 404: return
        except Exception: pass
    else: raise RuntimeError(a)
    x = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 5, 7]); x.index = pd.to_datetime(x[0], unit="ms"); (x[7] / x[5].where(x[5] > 0)).to_pickle(f)
if __name__ == "__main__":
    C, w, on, T = trades(); need = sorted({(c, str(t)[:10]) for c, t in zip(T.coin, T.t)})
    if sys.argv[1] == "fetch":
        with ThreadPoolExecutor(32) as ex: list(ex.map(get, need))
        print(len(need), "asked,", len(list(M.glob("*.pkl"))), "there"); sys.exit()
    px = pd.concat({c: pd.concat([pd.read_pickle(f) for f in sorted(M.glob(f"{c}_*.pkl"))]) for c in T.coin.unique()}); base = P.pay(w, C, cost=0.0).resample("D").sum(); on_day = w.abs().sum(axis=1).resample("D").sum() > 0; a = on_day.idxmax(); base = base[a:]
    per = lambda s: s.groupby(T.t.dt.normalize()).sum().reindex(base.index).fillna(0); turn = per(T.dq.abs() / T.n); out = {"trades": len(T), "earned per dollar traded at the close, bps": round(1e4 * float(base.sum() / turn.sum()), 1), "money traded a year, times the account": round(float(turn.sum()) / len(base) * 365, 1)}
    for k in (0, 1, 2, 5, 10):
        s = 0 if k == 0 else (px.reindex(pd.MultiIndex.from_arrays([T.coin, T.t + pd.Timedelta(minutes=k - 1)])).to_numpy() / T.ref.to_numpy() - 1); x = pd.Series(np.nan_to_num(T.dq * s / T.n), T.index); d = base - per(x)
        out[f"minute {k}"] = {"no price, % of trades": round(100 * float(np.isnan(s).mean()), 1) if k else 0, "wait, bps a dollar": round(1e4 * float(x.sum() / (T.dq.abs() / T.n).sum()), 2), "wait while in panic, on the way out": [round(1e4 * float(x[m].sum() / (T.dq.abs() / T.n)[m].sum()), 2) for m in (T["in"], ~T["in"])]} | {f"{b} bps": [P.sh(d - turn * b / 1e4), P.t(d - turn * b / 1e4)] for b in (9.5, 12, 15, 20)}
    print(json.dumps(out, indent=1)); P.Path(__file__).with_name("panic_fills.json").write_text(json.dumps(out, indent=1) + "\n")
