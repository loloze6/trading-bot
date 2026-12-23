"""Can deciding several times a day add bets that pay after real costs?
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/faster.py have | choose | check NAME
RULES, written before any result of this file (2026-12-24):
`have`: what our strategies earn per dollar traded, before costs, by their bar (1d, 4h, 1h), 2022 to 2026-08 on spot and traded prices, and to 2021 on spot:
  it must exceed 9.5 bps to pay. Known before: the hourly ones earn less on traded prices.
`choose`: 9 simple hourly rules, no other: the past move over L hours (1, 4, 24), in units of the coin's own usual move (30 days), clipped at 2, held H hours (1, 4, 24)
  by averaging the last H decisions. Whether to follow it or go against it is read from the sign of the result before costs, on the same days (this makes 18 tries).
  Prices: joined files, which are spot to 2022-03; the 25 research coins after 90 days; equal shares; 9.5 bps on every dollar traded; no netting with the bot.
  Days 2017-01-01 to 2021-12-31. A rule goes on if its t after costs is at least 2.5. `check` reads 2022-01-01 to 2026-08-31 once, for the best that goes on.
- Also shown: the same rules decided one hour late: a gain that dies with one hour is the bounce of the last trade between buyers' and sellers' price, not a bet.
- WRONG (faster trading does not pay for us) if no rule passes. Expected: large gains before costs at 1 hour, none after.
Why this can't leak: a decision at an hour's close uses closes to it and earns from the next hour."""
import json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import cross_section as cs, joined_replay as jo, replay_days as rd, traded as T
def per(x):  # gross earned, bps per dollar traded; dollars traded a day at size 1
    x = x.groupby(level=["day", "coin"]).sum(); c = x.index.get_level_values("coin"); c = c.str.removesuffix("USD"); g = x.r + x.t * c.map({k: T.bt.engine_cost(k) for k in c.unique()}).to_numpy(); return {"earned per dollar traded, bps": round(1e4 * float(g.sum() / x.t.sum()), 1), "after 9.5 bps": round(1e4 * float(g.sum() / x.t.sum()) - 9.5, 1)}
def hours(a, z):
    C = {}
    for c in jo.cn.common_record_coins():
        f = cs.LOCAL / f"joined/kraken_{c}USD_1h.csv"
        if f.exists(): d = pd.read_csv(f, usecols=["timestamp", "close"]); s = pd.Series(d.close.to_numpy(), index=pd.to_datetime(d.timestamp)); C[c] = s[~s.index.duplicated()][:str(pd.Timestamp(z) + pd.Timedelta("23h"))]
    C = pd.DataFrame(C).asfreq("h"); old = C.notna().cumsum() > 2160; return C[str(pd.Timestamp(a) - pd.Timedelta("60D")):].ffill(limit=3), old
def test(C, old, L, H, a, late=0):
    r = C.pct_change(fill_method=None); x = C / C.shift(L) - 1; s = (x / (r.rolling(720, min_periods=600).std() * L ** .5)).clip(-2, 2) / 2; w = s.where(old).fillna(0).rolling(H, min_periods=1).mean(); n = old.reindex(C.index).sum(axis=1).replace(0, np.nan); w = w.div(n, axis=0).fillna(0)
    h = w.shift(1 + late).fillna(0); g = (h * r.fillna(0)).sum(axis=1)[a:]; t = h.diff().abs().sum(axis=1)[a:]; return g.resample("D").sum(), t.resample("D").sum()
def show(g, t, sign):
    d = sign * g - 9.5e-4 * t; sh = lambda z: float(z.mean() / z.std() * 365 ** .5); return {"earned per dollar traded, bps": round(1e4 * float(sign * g.sum() / t.sum()), 1), "sharpe before costs": round(sh(sign * g), 2), "after": round(sh(d), 2), "t after": round(float(d.mean() / d.std() * len(d) ** .5), 2)}
if __name__ == "__main__":
    if sys.argv[1] == "have":
        P = T.parts(); out = {f"{s}, 2022 to 2026-08, {b}": per(P[s].xs(b, level="bar", drop_level=False)) for s in ("spot", "joined") for b in ("1d", "4h", "1h")}
        yr = lambda x: x.index.get_level_values("day").year
        x = P["joined"].xs("1h", level="bar", drop_level=False); out |= {f"joined, 1h, {k}": per(x[yr(x) == k]) for k in range(2022, 2027)}
        x = rd.load().assign(bar="x").set_index("bar", append=True); out["spot, 2018-09 to 2021, all bars"] = per(x[yr(x) <= 2021])
        D = {b: T.priced(P["joined"].xs(b, level="bar", drop_level=False)) for b in ("1d", "4h", "1h")}; k = pd.concat(D, axis=1).fillna(0); out["correlation of the days, joined"] = {f"{p} {q}": round(float(k[p].corr(k[q])), 2) for p, q in (("1d", "4h"), ("1d", "1h"), ("4h", "1h"))}
        sh = lambda z: round(float(z.mean() / z.std() * 365 ** .5), 2); out["whole book, sharpe with and without the hourly strategies"] = [sh(k.sum(axis=1)), sh(k["1d"] + k["4h"])]
    else:
        ch = sys.argv[1] == "choose"; a, z = ("2017-01-01", "2021-12-31") if ch else ("2022-01-01", "2026-08-31"); C, old = hours(a, z); print("coins", C.shape[1], C.index[[0, -1]]); out = {}
        for L in (1, 4, 24):
            for H in (1, 4, 24):
                n = f"move{L}_hold{H}"
                if not ch and n != sys.argv[2]: continue
                g, t = test(C, old, L, H, a); s = (1 if g.sum() > 0 else -1) if ch else json.loads((HERE / "faster_choose.json").read_text())[n]["way"]; g1, t1 = test(C, old, L, H, a, 1); out[n] = {"way": s, "traded a day": round(float(t.mean()), 2), **show(g, t, s), "one hour late": show(g1, t1, s)}; print(n, out[n], flush=True)
    print(json.dumps(out, indent=1)) if sys.argv[1] == "have" else None; (HERE / f"faster_{sys.argv[1]}.json").write_text(json.dumps(out, indent=1) + "\n")
