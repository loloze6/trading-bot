import sys, glob, pandas as pd, numpy as np
sys.path.insert(0, "reasoning/why/helper")
import chain as C
x = pd.read_pickle("/tmp/claude-0/-home-user-trading-bot/77c78ceb-51da-50f5-ac02-f7de79ba98a6/scratchpad/night/frame_v8.pkl")
g = C.groups(x, "market")
band = pd.Series(g.values, index=x.day.values).groupby(level=0).first()
costly, opp = ["fell hard", "fell"], ["rose", "rose hard"]
reg = x.drop_duplicates(["day", "coin"]).set_index(["day", "coin"]).box_regime
def own(path):
    c = pd.read_csv(path)
    c["day"] = pd.to_datetime(c.timestamp).dt.normalize()
    c = c.sort_values(["coin", "window", "day"])
    c["pos_prev"] = c.groupby(["coin", "window"]).position.shift(1)
    c = c.dropna(subset=["pos_prev"]).drop_duplicates(["coin", "day"])
    c = c[(c.day >= "2016-01-01") & (c.day <= "2021-12-31")]
    c["band"] = c.day.map(band)
    d = c.groupby("day").agg(pos=("pos_prev", "mean"), band=("band", "first"))
    a, b = d.pos[d.band.isin(costly)], d.pos[d.band.isin(opp)]
    se = np.sqrt(a.var() / len(a) + b.var() / len(b))
    unit = d.pos.abs().mean()
    return dict(before_falls=round(a.mean(), 4), before_rises=round(b.mean(), 4), gap=round(b.mean() - a.mean(), 4),
                gap_per_unit=round((b.mean() - a.mean()) / unit, 2) if unit else None, t=round((a.mean() - b.mean()) / se, 1), mean_abs=round(unit, 4))
for p in sys.argv[1:]:
    print(p.split("/")[-2][:60], own(p))
