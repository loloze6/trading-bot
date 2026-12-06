import numpy as np, pandas as pd, json, ast
from scipy import stats

def _lhv(x):
    if isinstance(x, dict):
        d = x
    else:
        try:
            d = json.loads(x)
        except Exception:
            try:
                d = ast.literal_eval(x)
            except Exception:
                return np.nan
    try:
        return float(d["vol_growth"]["last_history_value"])
    except Exception:
        return np.nan

def explore(data):
    rows = []
    hs = [5, 10, 20]
    # coin mean h-bar return on grid over all windows
    coinmean = {}
    for coin, wins in data["bars"].items():
        for h in hs:
            r = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    r.append(c[i + h] / c[i] - 1)
            coinmean[(coin, h)] = np.mean(r) if r else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            v = b["volume"].astype(float)
            rec = v.rolling(30).mean() / v.shift(30).rolling(30).mean() - 1
            lh = b["debug_info.components"].map(_lhv) if "debug_info.components" in b else pd.Series(np.nan, index=b.index)
            ratio = lh.where(lh.notna(), rec)
            yr = pd.to_datetime(b["timestamp"]).dt.year
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            for i in range(0, len(c), 10):
                if not inreg.iloc[i] or b["forecast"].iloc[i] == 0:
                    continue
                d = {"coin": coin, "win": w, "year": yr.iloc[i], "ratio": ratio.iloc[i],
                     "fc": b["forecast"].iloc[i], "lhv_ok": lh.notna().iloc[i]}
                for h in hs:
                    if i + h < len(c):
                        d["ex%d" % h] = c[i + h] / c[i] - 1 - coinmean[(coin, h)]
                        d["tot%d" % h] = c[i + h] / c[i] - 1
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    out["n_cases"] = len(df)
    out["lhv share"] = float(df["lhv_ok"].mean())
    df["side"] = np.where(df["fc"] < 0, "short(grown)", "long(shrunk)")
    out["by side"] = df.groupby("side")[["ex5", "ex10", "ex20", "tot10", "ratio"]].agg(["mean", "count"])
    df["q"] = pd.qcut(df["ratio"], 5, labels=False, duplicates="drop")
    out["by ratio quintile"] = df.groupby("q").agg(ratio=("ratio", "mean"), ex5=("ex5", "mean"),
                                                   ex10=("ex10", "mean"), ex20=("ex20", "mean"), n=("ex10", "count"))
    for h in hs:
        s = df.dropna(subset=["ex%d" % h, "ratio"])
        out["spearman ratio vs ex%d" % h] = str(stats.spearmanr(s["ratio"], s["ex%d" % h]))
        m = s["fc"] / 10 * s["ex%d" % h]
        out["main t h%d" % h] = float(m.mean() / (m.std() / np.sqrt(len(m))))
    out["by coin"] = df.groupby(["coin", "side"])["ex10"].agg(["mean", "count"]).unstack()
    out["by year"] = df.groupby(["year", "side"])["ex10"].agg(["mean", "count"]).unstack()
    sh = df[df["side"] == "short(grown)"].dropna(subset=["ex10"])
    out["short side ex10 t"] = float(stats.ttest_1samp(sh["ex10"], 0).statistic)
    sh["q2"] = pd.qcut(sh["ratio"], 3, labels=False, duplicates="drop")
    out["short side by ratio tercile"] = sh.groupby("q2").agg(ratio=("ratio", "mean"), ex10=("ex10", "mean"),
                                                             ex20=("ex20", "mean"), n=("ex10", "count"))
    return out
