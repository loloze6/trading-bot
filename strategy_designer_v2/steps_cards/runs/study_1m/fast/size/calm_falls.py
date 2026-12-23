"""The last variant of direction 8: FALLS THAT GO ON IN CALM, a short (approved by the study session).   VENV_PYTHON size/calm_falls.py   -> size/calm_falls.json, calm_falls_daily.csv
RULE AND BAR, written and committed before its result (the time is the commit's). The mirror of FALLS, nothing else changed: every 4 hours, for each of the 25 coins most traded AT THE TIME: calm = the last day's swing beside the coin's own month under the 20th
percentile of the list's year before; if calm and it fell over 24 hours, SELL a piece sized by the fall (in usual moves, at most 1), a quantity sold once, bought back 24 hours later. 9.5 bps a side; a short receives nothing where no rate is on file.
- 1 variant, 117 in all: **t at least 3.6**, sharpe above 0 in 3 of the 4 years 2018 to 2021, earning one bar late, on that list, 2018-08-26 to 2021.
- AND it must still earn after costs, on time and one bar late, on the coins that HAD a perpetual to sell that month (Binance's USDT perpetuals, archive from 2020-01: before that none is counted): 2 years only, so no t is asked there.
- Shown: the worst single piece (its highest price in the 24 hours, and at its end), the 10 best days out, a calm RISE sold (control), its link by day with the bot, and with the bot's worst 20 days.
- A CORRECTION made before running: I proposed it as "60 bps against 19 of costs". The 60 is beside an average day that rises 29 bps: the short itself earns about 30, less 19: about 10. **Expected: Sharpe 0 to 0.7, t under 2: it fails.** Run because it was
  asked and is the one idea for the days where the bot earns nothing.
Why this can't leak: as top25.py; a perpetual counts from the month after its first archive month."""
import json, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); import four, minutes, fast, once; from breaks import limits, HERE; from attack import t_
L = four.L
def perps(cs):
    f = HERE / "perpetuals.json"
    if not f.exists():
        def first(c):
            for s in (c, "1000" + c):
                t = urllib.request.urlopen(urllib.request.Request(f"https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?prefix=data/futures/um/monthly/klines/{s}USDT/1d/", headers={"User-Agent": "research-client"}), timeout=60).read().decode(); k = sorted(re.findall(r"-1d-(\d{4}-\d{2})\.zip<", t))
                if k and k[0] <= "2021-12": return c, k[0]
            return c, None
        with ThreadPoolExecutor(8) as ex: f.write_text(json.dumps({c: m for c, m in ex.map(first, cs) if m}, indent=0) + "\n")
    return json.loads(f.read_text())
def pieces(C, M, fell=True):
    a = C.pct_change(fill_method=None).abs(); u = a.rolling(720, min_periods=600).mean(); q = a.rolling(24, min_periods=20).mean() / u; m = ((C / C.shift(24) - 1) / (u * 24 ** .5)).clip(-1, 1); x = ((-m) if fell else m).clip(lower=0).where(q.lt(limits(q.where(M), .2), axis=0), 0).where(M, 0).fillna(0); at = lambda z: z[z.index.hour % 4 == 3].pipe(lambda y: y.set_axis(y.index - pd.Timedelta("3h"))); return -at(x) / 6, at(M)
if __name__ == "__main__":
    px = L.merged("1h"); M = L.members(px, "1h"); C = px["close"]; C4 = C.resample("4h").last(); high = L.merged("4h")["high"].reindex(index=C4.index, columns=C4.columns); PP = C4.ffill(); F = fast.cs.funding(pd.date_range(C4.index[0].normalize(), C4.index[-1].normalize()), list(C4)); F.index.name = None; F = F.reindex(C4.index.normalize()).set_axis(C4.index).fillna(0) / 6
    N = None; R = {}
    def book(x, late=0, cost=fast.COST): U = (x.shift(late) / PP).where(C4.notna(), 0).fillna(0).rolling(6, min_periods=1).sum(); h = U.shift(1).fillna(0); g, c, f = h * PP.diff().fillna(0), U.diff().fillna(U).abs() * PP * cost, h * PP.shift(1).fillna(0) * F; return g.fillna(0), c.fillna(0), f.fillna(0)
    x, k = pieces(C, M); k = k.reindex(C4.index).fillna(False).astype(bool); N = k.sum(axis=1).replace(0, np.nan); y, _ = pieces(C, M, False); fix = lambda z: z.reindex(C4.index).fillna(0); first = perps(list(C4.columns[k.any()])); had = pd.DataFrame({c: C4.index >= (pd.Timestamp(first[c] + "-01") + pd.offsets.MonthBegin(1) if c in first else pd.Timestamp("2100-01-01")) for c in C4}, C4.index); bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0][:"2021-12-31"]
    for n, (z, a) in {"the rule": (fix(x), L.A), "only coins with a perpetual": (fix(x).where(had, 0), "2020-02"), "control: a calm RISE sold": (fix(y), L.A)}.items():
        day = lambda late=0, cost=fast.COST: (lambda g, c, f: (g - c - f).sum(axis=1).div(N).fillna(0).resample("D").sum()[a:])(*book(z, late, cost)); d = day(); g, c, f = book(z); e = (1 + d).cumprod(); j = pd.concat([d, bot], axis=1).dropna(); w = j.iloc[:, 1].nsmallest(20).index
        R[n] = o = {"sharpe": fast.sh(d), "t": t_(d), "one bar late": fast.sh(day(1)), "double cost": fast.sh(day(0, 2 * fast.COST)), "bps a dollar traded (cost 9.5)": round(1e4 * float(g[a:].sum().sum() / (c[a:].sum().sum() / fast.COST)), 1), "by year": {int(i): fast.sh(v) for i, v in d.groupby(d.index.year)}, "a day %": round(100 * float(d.mean()), 4), "worst fall %": round(100 * float(1 - (e / e.cummax()).min()), 1), "without the 10 best days, t": t_(d.sort_values()[:-10]), "link with the bot, 1 day": round(float(j.corr().iloc[0, 1]), 2), "on the bot's 20 worst days, its usual days": round(float((j.iloc[:, 0] / j.iloc[:, 0].std())[w].mean()), 2), "pieces": int((z[a:] != 0).sum().sum())}
        if n == "the rule":
            d.rename("calm_falls").to_csv(HERE / "calm_falls_daily.csv", float_format="%.6g"); up = (high[::-1].rolling(6, min_periods=1).max()[::-1].shift(-1) / C4 - 1).where(z != 0)[a:].stack(); en = (PP.shift(-6) / C4 - 1).where(z != 0)[a:].stack(); s = lambda v: {f"{b.date()} {i}": f"+{100 * q:.0f} %" for (b, i), q in v.nlargest(4).items()}; o["worst rise against a piece, inside its 24 h"], o["worst at its end"] = s(up), s(en)
        print(n, json.dumps(o, default=float), flush=True)
    r, p = R["the rule"], R["only coins with a perpetual"]; R["PASSES"] = bool(r["t"] >= 3.6 and r["one bar late"] > 0 and sum(v > 0 for v in r["by year"].values() if v is not None) >= 3 and p["sharpe"] > 0 and p["one bar late"] > 0); print("PASSES", R["PASSES"]); (HERE / "calm_falls.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
