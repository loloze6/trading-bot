import numpy as np, pandas as pd, ast, json
from scipy import stats

def _touch(v):
    try:
        d = v if isinstance(v, dict) else (json.loads(v) if isinstance(v, str) else None)
    except Exception:
        try: d = ast.literal_eval(v)
        except Exception: return np.nan
    if not isinstance(d, dict): return np.nan
    t = d.get('touch')
    if isinstance(t, dict): return t.get('last_history_value', np.nan)
    return np.nan

def explore(data):
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}; usd = {}
    for coin, ws in data["bars"].items():
        for h in H:
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usd[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            f = b["forecast"].fillna(0).values
            c = b["close"].values
            touch = b["debug_info.components"].apply(_touch).values if "debug_info.components" in b else np.full(len(b), np.nan)
            seen = set(); low = 0.0
            for i in range(1, len(b)):
                if f[i] >= 0: low = 0.0; continue
                prev = f[i-1]
                if prev >= 0: low = 0.0
                s = -f[i]
                if s - low >= 2:
                    cell = i // 5
                    if cell not in seen:
                        seen.add(cell)
                        r = {"coin": coin, "win": w, "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                             "fabs": abs(f[i]), "touch": touch[i], "trend": b["regime_trend"].iloc[i],
                             "agit": b["regime_agitation"].iloc[i], "day": i + int(w[1:]) * 100000}
                        r["daykey"] = str(b["timestamp"].iloc[i])[:10]
                        for h in H:
                            if i + h < len(b):
                                r[f"u{h}"] = -(c[i+h]/c[i]-1 - drift[(coin, h)])
                                r[f"tot{h}"] = -(c[i+h]/c[i]-1)
                                r[f"s{h}"] = r[f"u{h}"] / usd[(coin, h)]
                        # prior 5d return and 20d return
                        r["ret5"] = c[i]/c[i-5]-1 if i >= 5 else np.nan
                        r["ret20"] = c[i]/c[i-20]-1 if i >= 20 else np.nan
                    low = s
                else:
                    low = min(low, s)
    df = pd.DataFrame(rows if False else [])
    # rebuild collected
    return _summ(data, H, drift, usd)

def _summ(data, H, drift, usd):
    pass
