"""Can panic_worst15 really be traded? Its own trades, unchanged, at prices one could get. A check, no new variant; written before the result (2026-12-24).
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/fills.py
 1. Fills: every trade is paid at the AVERAGE price traded in the 1st minute after the bar's close (then the 2nd, 5th, 10th), Binance's one-minute candles, instead of the close itself; costs come on top.
 2. Costs: 9.5 (paid on an average day), 12, 15, 20, 30 bps a side: in a panic books are thin and the average day's cost is too kind. How much more, to 2021, is not known here.
 3. Is it a few days or a few coins? Without its 5 best days; without each coin in turn; the long side and the short side against the average coin.
The candidate goes to the study session only if, filled in the 1st minute, t is still at least 2.9 at 9.5 bps, and it still earns at 15 bps (Sharpe above 0.5). Otherwise it is an idea that lives in
the seconds after a panic, and that is said.
Variants 22 `first` and 23 `ends` (minutes.py), written after worst15's result, to trade less for the same bet: same bar (23 variants: t 2.9), same checks. The one proposed as final candidate = among
those that pass the bar and both limits above, the highest Sharpe filled in the 1st minute at 15 bps. Choosing it uses days to 2021 only. Usage: fills.py worst | first | ends
Why this can't leak: positions are those of minutes.py, fixed at the bar's close; a fill uses only minutes after it."""
import io, json, os, sys, urllib.error, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import crowd as K, minutes as M, fetch_binance_daily as B; fast = K.fast; CACHE = Path(os.environ["STUDY_CACHE"])
def day(a):
    c, d = a; p = "BCC" if c == "BCH" and d < "2019-11-28" else c; m = d[:7]
    try: z = zipfile.ZipFile(io.BytesIO(B.get(f"https://data.binance.vision/data/spot/daily/klines/{p}USDT/1m/{p}USDT-1m-{d}.zip")))
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise
    x = pd.read_csv(z.open(z.namelist()[0]), header=None)[[0, 4, 5, 7]].astype(float); return pd.DataFrame({"t": pd.to_datetime(x[0], unit="ms").dt.floor("min"), "coin": c, "p": (x[7] / x[5]).where(x[5] > 0)})
def stat(d): return {"sharpe": fast.sh(d), "t": round(float(d.mean() / d.std() * len(d) ** .5), 2)}
if __name__ == "__main__":
    NAME = sys.argv[1]; rule = getattr(M, NAME); q = pd.read_pickle(CACHE / "quarters.pkl")["close"].reindex(columns=fast.COINS).dropna(axis=1, how="all"); px = fast.panel_from(q, "15min"); C = px["close"]; pos = rule(px, 4); J = fast.judge(pos, px, NAME, save=False, verbose=False); print(K.line(NAME, J), '| random', M.turned(pos, px))
    cut = C.index.get_loc(pd.Timestamp('2021-05-19 13:00')); assert np.allclose(rule({'close': C.iloc[:cut + 1]}, 4), pos.iloc[:cut + 1], atol=1e-9)
    h, r, g, c, f, t, n = fast.run(pos, px); tr = h.diff().fillna(0)      # the trade made at the open of bar i, which is the close of bar i - 1
    i, j = np.nonzero(tr.abs().to_numpy() > 1e-6); T = pd.DataFrame({"t": tr.index[i], "coin": tr.columns[j], "w": tr.to_numpy()[i, j], "ref": C.ffill().shift(1).to_numpy()[i, j], "n": n.to_numpy()[i]})
    P = CACHE / "minutes.pkl"; have = pd.read_pickle(P) if P.exists() else None; got = set() if have is None else set(zip(have.index.get_level_values(1), have.index.get_level_values(0).strftime("%Y-%m-%d")))
    need = sorted({(a, str(b)[:10]) for a, b in zip(T.coin, T.t)} - got); print(len(need), "coin-days to fetch", flush=True)
    if need:
        with ThreadPoolExecutor(24) as ex: new = [x for x in ex.map(day, need) if x is not None]
        have = pd.concat([x for x in (have, pd.concat(new).set_index(["t", "coin"]).p if new else None) if x is not None]); have = have[~have.index.duplicated()]; have.to_pickle(P)
    m = pd.read_pickle(P); D = lambda x: x.sum(axis=1).div(n).fillna(0).resample("D").sum(); on = h.abs().sum(axis=1).resample("D").sum() > 0; base = (D(g) - D(f))[on.idxmax():]; cost = D(c)[base.index] / fast.COST; out = {"trades": len(T)}
    for k in (0, 1, 2, 5, 10):
        if k == 0: slip = base * 0
        else:
            p = m.reindex(pd.MultiIndex.from_arrays([T.t + pd.Timedelta(minutes=k - 1), T.coin])).to_numpy(); ok = np.isfinite(p) & np.isfinite(T.ref); x = (T.w * (p / T.ref - 1) / T.n).where(ok, 0)      # bought higher or sold lower than the close = a loss
            slip = x.groupby(T.t.dt.normalize()).sum().reindex(base.index).fillna(0); out[f"minute {k}: trades with a price, %; cost of waiting, bps a dollar traded"] = [round(100 * float(ok.mean()), 1), round(1e4 * float(x.sum() / (T.w.abs() / T.n).sum()), 2)]
        out[f"filled at {'the close' if k == 0 else f'minute {k}'}"] = {f"{b} bps": stat(base - slip - cost * b / 1e4) for b in (9.5, 12, 15, 20, 30)}
        if k == 1: real = base - slip - cost * fast.COST
    out["minute 1, by year"] = {int(y): fast.sh(v) for y, v in real.groupby(real.index.year)}; out["minute 1, without its 5 best days"] = stat(real.drop(real.nlargest(5).index)); out["days with a position"] = int(on.sum())
    out["judge"] = J; w = {}
    for x in C.columns: a = fast.judge(rule({"close": C.drop(columns=x)}, 4), {**px, "close": C.drop(columns=x)}, "x", save=False, verbose=False, delays=(0,))["as decided"]; w[x] = a["t"]
    out["t without one coin (at the close)"] = w; mk = r.where(n.gt(0), 0).sum(axis=1).div(n)
    for nm, s in (("long", h.clip(lower=0)), ("short", h.clip(upper=0))): out[f"{nm} side against the average coin, bps a dollar-day"] = round(1e4 * float((s * r.sub(mk, axis=0)).sum().sum() / s.abs().sum().sum() * 96), 1)
    for k, v in out.items(): print(k, v) if k != 'judge' else None
    (K.HERE / f"fills_{NAME}.json").write_text(json.dumps(out, indent=1) + "\n")
