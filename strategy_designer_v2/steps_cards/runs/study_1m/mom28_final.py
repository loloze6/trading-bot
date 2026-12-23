"""The 28-day coin-against-coin book, read ONCE on 2022-01-01 to 2026-08-31. Final, whatever it says.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/mom28_final.py
Decided by the design session on 2026-12-23 at 23:48 Paris, on the operator's words "please work in autonomy"; committed before the reading.
THE RULE, unchanged from cross_section_wide.py (mom28): each day the 50 Binance USDT pairs most traded over 30 days, listed 90 days at least, dead ones included,
  no dollar, currency, gold, wrapped or leveraged token; ranked by their 28-day return; weight = rank minus the average rank, half long, half short; held 7 days
  (the average of the last 7 days' weights); decided at a close, earned from the next one. 15 bps on every dollar traded.
ADDED before the reading, because it is what a trader would pay: funding, Binance's own rates; a pair with none that day pays the day's middle rate.
THE PASS MARK: Sharpe over 0.5 after costs AND funding on all these days. Nothing else decides.
SHOWN beside: t; without funding; one day late; by year; longs and shorts apart; without its 5 best days; the best and worst coin; the link with the bot (bot_daily.csv.gz)
  and a quarter of the risk in it (90-day swings known the day before); the same rule on only the coins Kraken Futures lists today (flattering: they are the survivors).
Expected: Sharpe 0.3 to 0.9 (1.16 to 2021 was the best of 18 tries).
Why this can't leak: rank, value and age at d use days to d; the book earns from d+1; costs are charged after the fact."""
import io, json, os, subprocess, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); CACHE = Path(os.environ["STUDY_CACHE"]); OUT = HERE / "mom28_final.json"
assert not OUT.exists(), "already read once"
import cross_section as cs, cross_section_wide as cw
A, Z = "2022-01-01", "2026-08-31"; C, V, top = cw.load(Z); r, B = cs.books(C, V, top); w = B["mom28"]; used = sorted(w.columns[w["2021-12-20":].abs().sum() > 0]); f = CACHE / "funding_wide_2022.pkl"
def get(a):
    s, m = a
    for q in (s, "1000" + s):
        b = subprocess.run(["curl", "-sf", "--retry", "3", "-m", "60", "-A", "research-client", f"https://data.binance.vision/data/futures/um/monthly/fundingRate/{q}/{q}-fundingRate-{m}.zip"], capture_output=True).stdout
        if b[:2] == b"PK":
            z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(z.open(z.namelist()[0]), header=None); x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float)
            return s, pd.Series(x[2].to_numpy(), index=pd.to_datetime(x[0], unit="ms").dt.normalize().to_numpy()).groupby(level=0).sum()
    return s, None
if not f.exists():
    with ThreadPoolExecutor(32) as ex: R = [x for x in ex.map(get, [(s, str(m)) for s in used for m in pd.period_range("2022-01", "2026-08", freq="M")]) if x[1] is not None]
    pd.concat([x.rename("rate").to_frame().assign(pair=s) for s, x in R]).to_pickle(f)
d = pd.read_pickle(f); d.index.name = "day"; F = d.reset_index().pivot_table(index="day", columns="pair", values="rate", aggfunc="sum").reindex(index=C.index, columns=C.columns); known = F.notna(); F = F.apply(lambda x: x.fillna(x.median()), axis=1).fillna(0)
def book(w, G=F, late=0): return cs.run(w.shift(late).fillna(0) if late else w, r, G, 15e-4)[A:Z]
sh = lambda x: round(float(x.mean() / x.std() * 365 ** .5), 2); x = book(w); held = w.shift(1).fillna(0); main = cs.show(x, w[A:Z])
one = (held * r.fillna(0))[A:Z].sum().sort_values(); side = lambda m: sh((held.where(m, 0) * r.fillna(0) - held.where(m, 0) * F)[A:Z].sum(axis=1))
bot = pd.read_csv(HERE / "fast/bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; k = pd.concat({"bot": bot[A:], "x": x}, axis=1).dropna(); full = pd.concat({"bot": bot, "x": cs.run(w, r, F, 15e-4)}, axis=1).dropna(); u = (full / full.rolling(90, min_periods=60).std().shift(1)).dropna()[A:]
I = json.load(open(CACHE / "ins.json"))["instruments"]; K = {i["base"].upper().replace("XBT", "BTC") for i in I if i["symbol"].startswith("PF_") and i.get("tradeable")}; on = pd.Series({p: p[:-4] in K or p[:-4].removeprefix("1000") in K for p in C.columns}); _, B2 = cs.books(C, V, top & on)
out = {"PASSES (Sharpe over 0.5)": bool(main["sharpe"] > .5), "the reading": main, "share of the money with its own funding rate": round(float((held.abs() * known)[A:Z].sum().sum() / held.abs()[A:Z].sum().sum()), 2), "without funding": cs.show(book(w, F * 0), w[A:Z]), "one day late, sharpe": sh(book(w, late=1)),
       "by year": {int(y): {"sharpe": sh(g), "won %": round(100 * float(g.sum()), 1)} for y, g in x.groupby(x.index.year)}, "longs, shorts before trading costs, sharpe": [side(held > 0), side(held < 0)], "without its 5 best days, sharpe": sh(x.drop(x.nlargest(5).index)),
       "all coins' gain before costs, %": round(100 * float(one.sum()), 1), "best and worst three coins, %": [[(c, round(100 * v, 1)) for c, v in one[::-1].head(3).items()], [(c, round(100 * v, 1)) for c, v in one.head(3).items()]],
       "beside the bot": {"correlation, 7 days": round(float(k.resample("7D").sum().corr().iloc[0, 1]), 2), "bot": sh(u.bot), "with a quarter of the risk in it": sh(.75 * u.bot + .25 * u.x)}, "only coins on Kraken Futures today (survivors)": {"coins a day": round(float((top & on)[A:Z].sum(axis=1).mean())), **cs.show(book(B2["mom28"]), B2["mom28"][A:Z])}}
OUT.write_text(json.dumps(out, indent=1, default=float) + "\n"); print(json.dumps(out, indent=1, default=float))
