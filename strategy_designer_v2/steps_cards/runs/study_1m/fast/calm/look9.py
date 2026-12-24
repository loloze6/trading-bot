"""Dig 2, ninth look: the child's rule "a unit long in a coin while it is agitated and up over 30 days" caught 18 and 15 % of the move in the two periods (look8.py anyone), against 36 and 19 % for the bot in agitation.   VENV_PYTHON calm/look9.py   -> calm/tables/child.csv
Written before looking. Read once a day at midnight, held to the next, from the next hourly close (one hour late). Three groups beside each other: LONG agitated and up; the two controls: long calm and up; long up whatever the state.
- On ours 2018-21 and 2022-26 (each year), and on coins not used to find it: the 25 most traded at the time on Binance spot LESS OURS, 2018-09 to 2021 (scales/at_the_time.py). Later years of the other coins are not on this machine.
- Both factors: net bps a dollar traded (cost by coin and year from 2022, 9.5 bps before and for the others; funding .000237 a day paid by the long), dollars traded a day in % of an account cut in equal parts of the coins alive; gain a day, t from days.
- Link of its days with the bot's (bot_daily, to 2021 and after): if above 0.5 it is the bot's own bet said simply.
A FACT if agitated and up beats calm and up in all three groups. The rule comes out of a table of 48 cells: it is flattered on ours, not on the others.
Expected: true on the others to 2021; pays in 2023 and 2024 only; link with the bot 0.5."""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import look1 as L
from look1 import T, YS, N, HERE
from look4 import save
import fast
sys.path.insert(0, str(HERE.parent / "scales")); K1 = L.cost()
bot = pd.read_csv(HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; R = []
def go(H, name, spans, member=None):
    a = H.pct_change(fill_method=None).abs(); q = a.rolling(24, min_periods=20).mean() / a.rolling(720, min_periods=600).mean(); qm = q if member is None else q.where(member); lo, hi = L.limits(qm, .2), L.limits(qm, .8); S = pd.DataFrame(np.where(q.lt(lo, axis=0), 0, np.where(q.gt(hi, axis=0), 2, 1)), q.index, q.columns).where(qm.notna() & lo.notna().to_numpy()[:, None]); k = H.index.hour == 23; S, U = S[k], (H / H.shift(720) > 1)[k]; r = (H.shift(-25) / H.shift(-1) - 1)[k]; n = S.notna().sum(axis=1)
    for lab, p in (("agitated and up 30 days", (S == 2) & U), ("calm and up", (S == 0) & U), ("up, any state", S.notna() & U)):
        w = p.astype(float).where(r.notna(), 0); tr = w.diff().abs()
        for s, (x, y) in spans.items():
            c = pd.DataFrame({z: (K1.loc[z, int(s)] if z in K1.index and s.isdigit() else K1.loc[z].mean() if z in K1.index and x >= "2022" else 9.5) for z in w}, index=w.index) * 1e-4; g = (w * r).sum(axis=1); net = (g - (tr * c).sum(axis=1) - w.sum(axis=1) * .000237)[x:y]; g, t, m = g[x:y], tr.sum(axis=1)[x:y], n[x:y].replace(0, np.nan); d = (net / m).fillna(0); d.index = d.index.normalize() + pd.Timedelta("1D"); j = pd.concat([d, bot], axis=1).dropna()
            R.append({"coins": name, "years": s, "long": lab, "caught %": round(100 * float((w * r)[x:y].sum().sum() / (w * r.abs())[x:y].sum().sum()), 1), "bps a unit held, before costs": round(1e4 * float(g.sum() / w[x:y].sum().sum()), 1), "net bps a dollar traded": round(1e4 * float(net.sum() / t.sum()), 1), "traded a day, % of the account": round(100 * float((t / m).mean()), 1), "gain a day, bps": round(1e4 * float(d.mean()), 1), "t": round(float(d.mean() / d.std() * len(d) ** .5), 1), "Sharpe": fast.sh(d), "link with the bot": round(float(j.corr().iloc[0, 1]), 2) if len(j) > 100 else None})
H = pd.concat([fast.panel("1h")["close"], fast.panel("1h", observe=True)["close"]["2022":]]); H = H[~H.index.duplicated()]; go(H, "ours", {"2018-21": ("2018-09", "2021-12-30"), "2022-26": ("2022", "2026-08-29"), **{str(y): (str(y), str(y) if y < 2026 else "2026-08-29") for y in YS}})
import at_the_time as AT
px = AT.merged("1h"); M = AT.members(px, "1h"); o = [c for c in px["close"] if c not in px["ours"]]; go(px["close"][o], "the others, most traded then", {"2018-21": ("2018-09", "2021-12-30"), **{str(y): (str(y), str(y) if y < 2021 else "2021-12-30") for y in (2019, 2020, 2021)}}, M[o]); print("last hour of the others", px["close"][o].index.max(), "| others alive a day", round(float(M[o].sum(axis=1)["2018-09":].mean()), 1))
pd.set_option("display.width", 260); save(R, "child")
