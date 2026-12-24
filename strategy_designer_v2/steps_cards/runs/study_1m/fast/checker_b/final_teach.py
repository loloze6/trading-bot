"""Teaches my rebuild (mine) or the author's own code (author) quarter after quarter to 2026-07-01, keeps the positions: /root/d/final_pos_<who>.pkl"""
import sys; from final_base import *
who = sys.argv[1]; P = candles(); age = P["c"].notna().cumsum()
if who == "mine":
    X, u, ok, lc = base.signals(P); s, w = base.teach(X, u, ok, lc); pos = base.hold((s * w).where(age >= 2160)); pos.to_pickle(D / "final_pos_mine.pkl")
else:
    A = os.environ["AUTHOR"]; os.environ["LEARN_CACHE"] = A; os.environ["JOBS"] = "1"; sys.path.insert(0, A); import signals as S, walk as W; os.makedirs(A + "/hours_f", exist_ok=True)
    P["c"].loc[:"2019-11-28 09:00", "BCH"] = np.nan; LAST = pd.Timestamp("2026-08-31 23:00")
    for c in ALL: d = pd.DataFrame({"open": P["o"][c], "high": P["h"][c], "low": P["l"][c], "close": P["c"][c], "value": P["q"][c], "trades": P["n"][c], "taker": P["tq"][c]}).set_axis(IDX - pd.Timedelta(hours=1)); d[d.close.notna()].to_pickle(f"{A}/hours_f/{c}.pkl")
    order = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split(); X, b = S.build(order, LAST, S.load(order, LAST, "hours_f")); Q = pd.date_range("2022-01-01", "2026-10-01", freq="QS")
    def part(q): s, w, *_ = W.walk("trees", 4, X, b, b["close"], quarters=q); k = slice(q[0], q[1] - pd.Timedelta("1h")); return s[k], w[k]
    g = Parallel(3)(delayed(part)(Q[i:i + 2]) for i in range(len(Q) - 1)); s, w = (pd.concat([x[j] for x in g]).reindex(b["close"].index) for j in (0, 1))
    pos = W.rule((s * w * b["s"] * 2).where(b["age"] >= 2160)); pos.index = pos.index + pd.Timedelta(hours=1); pos.reindex(IDX).fillna(0)[ALL].to_pickle(D / "final_pos_author.pkl")
print(who, "done", flush=True)
