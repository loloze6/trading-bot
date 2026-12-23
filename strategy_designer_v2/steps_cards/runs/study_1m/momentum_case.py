"""The 28-day coin-against-coin book: what is left once funding is charged, and can Kraken Futures trade it? 2022 on is NOT read (only which coins were
the 50 most traded on the last day, not what they returned).
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/momentum_case.py
Written before the result: nothing is chosen here. Funding: Binance's own perpetuals' rates (public archive, by month), 2020-01 to 2021-12; a pair with
no rate that day pays the day's middle rate; before 2020 none existed, so 2020-2021 is the only honest reading. The case is WRONG if funding
takes more than a third of its 2020-2021 result, or if under 35 of the 50 coins trade on Kraken Futures.
Why this can't leak: a cost charged after the fact."""
import io, json, os, subprocess, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); CACHE = Path(os.environ["STUDY_CACHE"])
import cross_section as cs, cross_section_wide as cw
C, V, top = cw.load("2021-12-31"); r, B = cs.books(C, V, top); w = B["mom28"]; used = sorted(w.columns[(w["2020":].abs().sum() > 0)]); f = CACHE / "funding_wide.pkl"
def get(a):
    s, m = a
    for q in (s, "1000" + s):
        b = subprocess.run(["curl", "-sf", "--retry", "3", "-m", "60", "-A", "research-client", f"https://data.binance.vision/data/futures/um/monthly/fundingRate/{q}/{q}-fundingRate-{m}.zip"], capture_output=True).stdout
        if b[:2] == b"PK":
            z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(z.open(z.namelist()[0]), header=None); x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float)
            return s, pd.Series(x[2].to_numpy(), index=pd.to_datetime(x[0], unit="ms").dt.normalize()).groupby(level=0).sum()
    return s, None
if not f.exists():
    with ThreadPoolExecutor(24) as ex: R = [x for x in ex.map(get, [(s, str(m)) for s in used for m in pd.period_range("2020-01", "2021-12", freq="M")]) if x[1] is not None]
    pd.concat([x.rename(s) for s, x in R]).to_frame("rate").assign(pair=[s for s, x in R for _ in x]).to_pickle(f)
d = pd.read_pickle(f); d.index.name = "day"; F = d.reset_index().pivot_table(index="day", columns="pair", values="rate", aggfunc="sum").reindex(index=C.index, columns=C.columns); known = F.notna()
F = F.apply(lambda x: x.fillna(x.median()), axis=1); a, z = "2020-01-01", "2021-12-31"; held = w.shift(1).fillna(0); out = {"pairs used": len(used), "share of the money with its own rate": round(float((held.abs() * known)[a:z].sum().sum() / held.abs()[a:z].sum().sum()), 2), "by year": {}}
for n, G in (("no funding", F * 0), ("funding", F.fillna(0))): x = cs.run(w, r, G, 15e-4)[a:z]; out[n] = cs.show(x, w[a:z]); out["by year"][n] = {int(y): round(100 * float(g.sum()), 1) for y, g in x.groupby(x.index.year)}
q = pd.read_pickle(CACHE / "binance_daily.pkl"); q = q[(q.day > "2026-08-01") & (q.day <= "2026-08-31") & q.pair.map(cw.ok)].groupby("pair").value.mean().nlargest(50); I = json.load(open(CACHE / "ins.json"))["instruments"]; T = {t["symbol"]: t for t in json.load(open(CACHE / "tick.json"))["tickers"]}
K = {i["base"].upper().replace("XBT", "BTC"): i["symbol"] for i in I if i["symbol"].startswith("PF_") and i.get("tradeable")}; hit = {p[:-4]: K.get(p[:-4]) or K.get(p[:-4].removeprefix("1000")) for p in q.index}; on = {c: s for c, s in hit.items() if s}
sp = pd.Series({c: 1e4 * (T[s]["ask"] - T[s]["bid"]) / T[s]["ask"] for c, s in on.items() if T.get(s, {}).get("bid") and T[s].get("ask")}); vol = pd.Series({c: T[s].get("volumeQuote") or 0 for c, s in on.items() if s in T})
out |= {"of the 50 most traded, on Kraken Futures": len(on), "not on it": sorted(set(hit) - set(on)), "spread there, bps: middle, 1 in 10 above": [round(float(sp.median()), 1), round(float(sp.quantile(.9)), 1)], "traded a day there, USD: middle, 1 in 10 below": [round(float(vol.median())), round(float(vol.quantile(.1)))]}
print(json.dumps(out, indent=1)); (HERE / "momentum_case.json").write_text(json.dumps(out, indent=1) + "\n")
