"""Crossing 11: the others' weak signals, all in one model with ours. 4 variants, one a set (21 in all; bar for up to 30: t 2.9). Written 2026-12-24 before any of these results.
  VENV_PYTHON together.py teach gap|crowd|patterns|all     -> LEARN_CACHE/together_<set>.pkl            VENV_PYTHON together.py table     -> tables/together.json, .md
Same trees, horizon (4 hours), walk, rule and settings as learning_trees_4h; only signals are added to its 40:
 gap       bitcoin and ether dearer on Coinbase than elsewhere (premium/share/us_gap_1h.csv.gz): its value and its change over 4 hours, the same for all coins
 crowd     every file of crowd/share/signals (way, 0 when the signal is off), failed ones too
 patterns  every file of patterns/share/signals, the same way
 all       the three together
 events and state   added 2026-12-24 AFTER the four were read (the study session's request; variant 23): events/share/signals (Friday, known dates) and size/share/signals (calm 1, between 0, agitated -1);
           same condition. EXPECTED: nothing, the 40 hold the day of the week and the swing already.
WRITTEN BEFORE: a set ADDS if its Sharpe is above the candidate's by at least 0.3 on Binance's first minute AND on Kraken's first trade after the signal (another seed alone moved it by up to 0.2). The
candidate for the final read is NOT replaced whatever comes: a set that adds is a second idea, to be judged after.  EXPECTED: gap +0.1, crowd +0.1, patterns 0 or less, all +0.1: our 40 already hold most of it.
Said openly: the others chose their signals knowing the years to 2021; the model weighs them on the past only, but which signals exist is not free of hindsight.
Why this can't leak: a signal enters the row of hour t only if its known_at is at or before that hour's close; the gap is stamped by its hour's start and known at its end; walk.py's training cut."""
import json, sys
import numpy as np, pandas as pd
import walk as W, signals as S, fast, figures as G
SETS = {"gap": ["gap"], "crowd": ["crowd"], "patterns": ["patterns"], "all": ["gap", "crowd", "patterns"], "events and state": ["events", "size"]}
def shared(kind, ix, cols):
    R = W.HERE.parent; out = {}
    if kind == "gap":
        z = pd.read_csv(R / "premium/share/us_gap_1h.csv.gz", index_col=0, parse_dates=True).iloc[:, 0].reindex(ix)
        for n, v in {"gap": z, "gap change": z - z.shift(4)}.items(): out[n] = pd.DataFrame(np.repeat(v.to_numpy("float32")[:, None], len(cols), 1), ix, cols)
        return out
    for f in sorted((R / kind / "share/signals").glob("*.csv.gz")):
        d = pd.read_csv(f, parse_dates=["known_at"]); assert set(d.columns) >= {"known_at", "coin", "way"}, f; d["row"] = d.known_at.dt.ceil("h") - pd.Timedelta("1h")      # known at 13:45 -> the row whose close is 14:00
        if not (d.way == 0).any():      # a file of dated events writes no end: the signal ends after its own hours (found after a first run that left them on for good: 3.91 / 3.46, thrown away)
            e = d.assign(known_at=d.known_at + pd.to_timedelta(d.hours, unit="h"), way=0.0); d = pd.concat([d, e]); d["row"] = d.known_at.dt.ceil("h") - pd.Timedelta("1h")
        w = d.sort_values("known_at").drop_duplicates(["row", "coin"], keep="last").pivot(index="row", columns="coin", values="way"); w = w.reindex(w.index.union(ix)).ffill().reindex(index=ix, columns=cols).fillna(0); out[f"{kind}: {f.name[:-7]}"] = w.astype("float32")
    return out
if __name__ == "__main__":
    X, b = S.build(fast.COINS); C = b["close"]
    if sys.argv[1] == "teach":
        k = " ".join(sys.argv[2:]); more = {a: v for s in SETS[k] for a, v in shared(s, C.index, C.columns).items()}; s, w, m, names = W.walk("trees", 4, X | more, b, C); imp = pd.Series(m.booster_.feature_importance("gain"), names); imp /= imp.sum()
        pd.to_pickle({"gain": (s * w * b["s"] * 2).where(b["age"] >= 2160), "added": len(more), "weight": round(100 * float(imp[list(more)].sum()), 1), "top": {a: round(100 * float(v), 1) for a, v in imp[list(more)].nlargest(6).items()}}, S.CACHE / f"together_{k}.pkl"); print(k, len(more), "taught", flush=True)
    else:
        z = pd.read_pickle(S.CACHE / "said_trees_4h_real.pkl"); T = {"the candidate": {"gain": (z["size"] * z["way"] * b["s"] * 2).where(b["age"] >= 2160), "added": 0, "weight": 0, "top": {}}} | {k: pd.read_pickle(S.CACHE / f"together_{k}.pkl") for k in SETS}; Cj = C.where(b["age"] >= 2160)["2018-04-01":]; Cj = Cj.loc[:, Cj.notna().any()]
        at = {"Binance, minute 1": G.filled(1, Cj), "Kraken, first trade after": G.first_trade(fast.panel("1h"))["2018-04-01":]}; out = {k: {a: G.figures(W.rule(v["gain"]), c) for a, c in at.items()} | {x: v[x] for x in ("added", "weight", "top")} for k, v in T.items()}; base = out["the candidate"]
        cell = lambda x: f"{x['9.5 bps']} ({x['t']}) / {x['9.5 bps, late']} / {x['15 bps']} / {x['20 bps']}"; t = "| Signals added | How many | Their weight in the last model of the way, of 100 | " + " | ".join(f"{a}: Sharpe (t) / late / 15 bps / 20 bps" for a in at) + " | Adds |\n|" + "---|" * 6 + "\n" + "\n".join(f"| {k} | {v['added']} | {v['weight']} | " + " | ".join(cell(v[a]) for a in at) + f" | {'-' if k == 'the candidate' else 'yes' if all(v[a]['9.5 bps'] - base[a]['9.5 bps'] >= .3 for a in at) else 'no'} |" for k, v in out.items()) + "\n\nHeaviest added signals: " + "; ".join(f"{k}: {v['top']}" for k, v in out.items() if v["top"]) + "\n"
        (W.RES / "together.json").write_text(json.dumps(out, indent=1) + "\n"); (W.RES / "together.md").write_text(t); print(t)
