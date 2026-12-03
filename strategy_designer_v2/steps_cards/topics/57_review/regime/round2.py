"""The regime's picture, second round (runs/REGIME_PICTURE_RUN.md): a longer length alone, a choppy state, the
agitation held. Reads the 25 portfolio coins' daily closes only; NO RETURN OF ANY STRATEGY OR OF HOLDING IS READ.
WHY THIS CANNOT LEAK: each state uses closes up to its own day."""
import numpy as np, pandas as pd
from picture import HERE, START, SHORT, closes, lab, confirmed, spells, coins


def rules(c):
    out = {}
    for n, name in ((300, "T6a close against its 300-day mean"), (400, "T6b close against its 400-day mean")):
        m = c.rolling(n).mean()
        out[name] = lab(c > m, c <= m, m.notna(), "unknown")
    for n, name in ((200, "T7a 200-day return, 10 %"), (365, "T7b 365-day return, 10 %")):
        r = (c / c.shift(n) - 1) * 100
        out[name] = lab(r > 10, r < -10, r.notna(), "choppy")
    m200, m50 = c.rolling(200).mean(), c.rolling(50).mean()
    k = m200.notna()
    out["T3c 200-day mean held 20 days, else choppy"] = confirmed(c > m200, 20, k).replace({"unknown": "choppy"})
    gap = (m50 / m200 - 1) * 100
    out["T4c 50 against 200-day mean, choppy within 5 %"] = lab(gap > 5, gap < -5, k, "choppy")
    ret = c.diff() / c
    for n, name in ((30, "V3 30-day swing, year's median, held 20 days"), (90, "V4 90-day swing, year's median, held 20 days")):
        rank = ret.rolling(n).std().rolling(366).apply(lambda w: (w <= w[-1]).mean(), raw=True)
        out[name] = confirmed(rank > 0.5, 20, rank.notna()).replace({"rising": "agitated", "falling": "calm"})
    s90, s365 = ret.rolling(90).std(), ret.rolling(365).std()
    out["V5 90-day swing against 365-day swing"] = lab(s90 > s365, s90 <= s365, s365.notna(), "unknown").replace({"rising": "agitated", "falling": "calm"})
    return out


def main():
    px = {c: closes(c) for c in coins.portfolio_group()}
    per = {c: rules(s) for c, s in px.items()}
    rows = []
    for name in per["BTC"]:
        sp, n_days, changes, ten = [], 0, 0, []
        passage = total = 0
        for c in px:
            st = per[c][name]; st = st[st.index >= START].dropna()
            if st.empty:
                continue
            x = spells(st).reset_index(drop=True); sp.append(x)
            n_days += len(st); changes += len(x) - 1
            if len(st) >= 3600:
                ten.append(x[x.days >= SHORT].groupby("state").size())
            if name.startswith("T3c"):
                ch = x[x.state == "choppy"]
                total += ch.days.sum()
                for i in ch.index:
                    if 0 < i < len(x) - 1 and x.days[i] == 19 and x.state[i - 1] != x.state[i + 1]:
                        passage += 19
        x = pd.concat(sp)
        for state, y in x.groupby("state").days:
            t = [int(s.get(state, 0)) for s in ten]
            rows.append({"rule": name, "state": state, "median_days": int(y.median()), "mean_days": round(y.mean(), 1),
                         "under_10_days_share": round((y < SHORT).mean(), 3), "days_share": round(y.sum() / n_days, 3),
                         "periods_10d_ten_year_coin": int(np.median(t)) if t else None,
                         "changes_per_coin_year": round(changes / (n_days / 365.25), 1)})
        if name.startswith("T3c"):
            print(f"T3c: choppy days that are a plain 19-day passage between rising and falling: {100 * passage / total:.0f} %")
    df = pd.DataFrame(rows); df.to_csv(HERE / "round2.csv", index=False)
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
