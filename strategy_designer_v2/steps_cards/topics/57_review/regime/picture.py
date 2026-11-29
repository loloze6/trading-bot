"""The regime's picture (runs/REGIME_PICTURE_RUN.md): candidate rules compared on how long their states last. Reads
the 25 portfolio coins' daily closes only; NO RETURN OF ANY STRATEGY OR OF HOLDING IS READ. WHY THIS CANNOT LEAK: each
state uses closes up to its own day."""
import sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "common"))
import coins  # noqa: E402

START, SHORT = "2016-01-01", 10


def closes(c):
    d = pd.read_csv(coins.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"])
    d["day"] = pd.to_datetime(d.timestamp.astype(str).str[:10])
    return d.drop_duplicates("day").set_index("day").close.astype(float)


def lab(up, down, known, other):
    """A Series of 'rising' / 'falling' / other, None before the rule has its history."""
    s = pd.Series(other, index=up.index, dtype=object)
    s[up] = "rising"; s[down] = "falling"
    return s.where(known)


def confirmed(side, n, known):
    run = side.groupby((side != side.shift()).cumsum()).cumcount() + 1
    ok = run >= n
    return lab(ok & side, ok & ~side, known, "unknown")


def trend_rules(c):
    r60 = (c / c.shift(60) - 1) * 100
    m200, m50 = c.rolling(200).mean(), c.rolling(50).mean()
    k = m200.notna()
    gap = (c / m200 - 1) * 100
    above = c > m200
    return {"T0 today's: 60-day return, 10 %": (lab(r60 > 10, r60 < -10, r60.notna(), "choppy"), 60),
            "T1 close against its 200-day mean": (lab(above, ~above, k, "unknown"), 200),
            "T2a ... with a band of 5 %": (lab(gap > 5, gap < -5, k, "unknown"), 200),
            "T2b ... with a band of 10 %": (lab(gap > 10, gap < -10, k, "unknown"), 200),
            "T3a ... confirmed 10 days": (confirmed(above, 10, k), 210),
            "T3b ... confirmed 20 days": (confirmed(above, 20, k), 220),
            "T4 50-day mean against 200-day mean": (lab(m50 > m200, m50 <= m200, k, "unknown"), 200),
            "T5 aligned: close, 50-day, 200-day": (lab((c > m50) & (m50 > m200), (c < m50) & (m50 < m200), k, "unknown"), 200)}


def vol_rules(c):
    ret = c.diff() / c
    out = {}
    for name, n in (("V0 today's: 30-day swing, the year's median", 30), ("V2 90-day swing, the year's median", 90)):
        rank = ret.rolling(n).std().rolling(366).apply(lambda w: (w <= w[-1]).mean(), raw=True)
        out[name] = (lab(rank > 0.5, rank <= 0.5, rank.notna(), "unknown").replace({"rising": "agitated", "falling": "calm"}), n + 365)
        if n == 30:
            out["V1 ... with a band (40th to 60th)"] = (lab(rank > 0.6, rank < 0.4, rank.notna(), "unknown").replace({"rising": "agitated", "falling": "calm"}), n + 365)
    return out


def spells(s):
    s = s.dropna()
    run = (s != s.shift()).cumsum()
    g = s.groupby(run)
    return pd.DataFrame({"state": g.first(), "days": g.size()})


def main():
    px = {c: closes(c) for c in coins.portfolio_group()}
    rows = []
    for kind, maker, a, b in (("trend", trend_rules, "rising", "falling"), ("agitation", vol_rules, "agitated", "calm")):
        names = list(maker(px["BTC"]))
        for name in names:
            sp, days, changes, years, per10, agree = [], [], 0, 0.0, [], []
            btc = maker(px["BTC"])[name][0]
            for c, s in px.items():
                st, need = maker(s)[name]
                st = st[st.index >= START].dropna()
                if st.empty:
                    continue
                x = spells(st); sp.append(x); days.append(st)
                changes += len(x) - 1; years += len(st) / 365.25
                if len(st) >= 3600:                         # a coin with about ten years of states
                    per10.append({k: int(((x.state == k) & (x.days >= SHORT)).sum()) for k in (a, b)})
                if c != "BTC":
                    j = pd.concat([st, btc.reindex(st.index)], axis=1).dropna()
                    j = j[j.iloc[:, 0].isin([a, b]) & j.iloc[:, 1].isin([a, b])]
                    agree.append((j.iloc[:, 0] == j.iloc[:, 1]).mean() if len(j) else np.nan)
            x, d = pd.concat(sp), pd.concat(days)
            named = x[x.state.isin([a, b])]
            row = {"kind": kind, "rule": name, "history_days": need}
            for k in (a, b):
                y = x[x.state == k].days
                row[f"{k}_median_days"], row[f"{k}_mean_days"] = int(y.median()), round(y.mean(), 1)
                row[f"{k}_periods_10d_all_coins"] = int((y >= SHORT).sum())
                row[f"{k}_periods_10d_ten_year_coin"] = int(np.median([p[k] for p in per10])) if per10 else None
                row[f"{k}_days_share"] = round((d == k).mean(), 3)
            row["other_days_share"] = round((~d.isin([a, b])).mean(), 3)
            row["periods_under_10_days_share"] = round((named.days < SHORT).mean(), 3)
            row["changes_per_coin_year"] = round(changes / years, 1)
            row["same_as_btc_share"] = round(float(np.nanmean(agree)), 3)
            rows.append(row)
        print(f"\n== the {kind}: {a} | {b}")
        print(f"{'rule':44} {'median days':>12} {'mean days':>12} {'under 10 d %':>12} {'changes/yr':>10} {'days %: ' + a[:3] + ' ' + b[:3] + ' other':>22} {'periods (10y coin)':>18} {'history':>7} {'as BTC %':>8}")
        for r in rows:
            if r["kind"] != kind:
                continue
            print(f"{r['rule']:44} {r[a + '_median_days']:5d} |{r[b + '_median_days']:5d} {r[a + '_mean_days']:5.0f} |{r[b + '_mean_days']:5.0f} {100 * r['periods_under_10_days_share']:12.0f} {r['changes_per_coin_year']:10.1f} "
                  f"{100 * r[a + '_days_share']:8.0f} {100 * r[b + '_days_share']:4.0f} {100 * r['other_days_share']:5.0f}    {str(r[a + '_periods_10d_ten_year_coin']):>6} |{str(r[b + '_periods_10d_ten_year_coin']):>5}     {r['history_days']:7d} {100 * r['same_as_btc_share']:8.0f}")
    pd.DataFrame(rows).to_csv(HERE / "picture.csv", index=False)


if __name__ == "__main__":
    main()
