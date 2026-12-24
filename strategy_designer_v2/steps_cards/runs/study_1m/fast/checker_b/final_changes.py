"""The reading recounted from the author's published list of changes (known_at, coin, way), my prices and counting; keeps /root/d/final_pos_changes.pkl, which ahead.py reads.
Then beside its published days on the mark. Why this can't leak: a change is used from its known_at on."""
from final_base import *
T = Path("../learning/tables"); x = pd.read_csv(T / "final_changes.csv.gz", parse_dates=["known_at"]); p = x.pivot(index="known_at", columns="coin", values="way"); assert not x.duplicated(["known_at", "coin"]).any() and p.index.isin(IDX).all()
pos = p.reindex(index=IDX, columns=ALL).ffill().fillna(0); pos.to_pickle(D / "final_pos_changes.pkl"); a = pd.read_pickle(D / "final_pos_author.pkl"); k = IDX >= pd.Timestamp("2022-01-01")
print("changes", len(x), x.known_at.min(), x.known_at.max(), "hours and coins where my run of the author's code differs:", int((a != pos)[k].to_numpy().sum()), "of", int(pos[k].size), a.columns[(a != pos)[k].any()].tolist())
M = kraken("mark")["close"]; live = M.notna(); fu = funding(); d0, _ = judge(pos, M.ffill(limit=6), live, fu, cost=0); d, r = judge(pos, M.ffill(limit=6), live, fu); print("mark", clean(r))
y = pd.read_csv(T / "final_mark_daily.csv.gz", index_col=0, parse_dates=True); y.index = y.index.tz_localize(None); net = y.iloc[:, 0] - y["traded"] * 9.5e-4; z = pd.concat([d0, y.iloc[:, 0], d, net], axis=1, keys=["mine0", "his0", "mine", "his"]).dropna()
s = lambda v: round(v.mean() / v.std() * 365.25 ** .5, 3); print("days in common", len(z), "of", len(y), "| Sharpe at 9.5: mine", s(z.mine), "published days", s(net), "| link of the days", round(z.mine0.corr(z.his0), 5), "largest difference of a day, %", round(100 * (z.mine0 - z.his0).abs().max(), 3))
