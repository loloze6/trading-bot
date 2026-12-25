"""Dig 18, pull: for the checker: the filled days of every 1-hour and 4-hour strategy v28's replay held, in the windows it was held.   -> pull/tables/held_filled.csv.gz (strategy, day, coin, ret, prev_pos, turn); held_names.csv (strategy, its full name, bar, windows held)
Also the size of a compact copy of the records a deciding test reads (card 84): v28's and v8's strategies, whole records, same columns.   Why this can't leak: a copy of finished rows."""
import sys; sys.argv = ["whole.py", "x"]; sys.path.insert(0, "pull"); import whole as w; import pandas as pd, json, gzip
held = json.load(gzip.open(w.V / "honest.held.json.gz"))["distinct_bets"]; on = {}
for k, v in held.items():
    for h in v: on.setdefault(h, []).append(int(k) + 1)
P, N = [], []
for h, ws in on.items():
    b = w.jr.ROWS[h]["bar"]
    if b == "1d": continue
    f = w.O / "fill" / f"{w.jo.name(h)}.pkl"; d = pd.read_pickle(f)[0] if f.exists() else None; N.append({"strategy": w.jo.name(h), "full name": h, "bar": b, "windows held": " ".join(map(str, ws)), "filled rows": 0})
    if d is not None: d = d.reset_index(); d = d[d.day.map(w.WI).isin(ws)]; N[-1]["filled rows"] = len(d); P.append(d.assign(strategy=w.jo.name(h)))
x = pd.concat(P)[["strategy", "day", "coin", "ret", "prev_pos", "turn"]].sort_values(["strategy", "coin", "day"]); f = w.T / "held_filled.csv.gz"; x.to_csv(f, index=False, float_format="%.8g", compression={"method": "gzip", "mtime": 0}); pd.DataFrame(N).to_csv(w.T / "held_names.csv", index=False); print(len(N), "strategies,", len(x), "rows,", round(f.stat().st_size / 1e6, 2), "MB")
ks = {b["key"] for v in ("v8", "v28") for b in json.loads((w.V.parent / v / "portfolio.json").read_text())["books"]}; o = []
for k in sorted(ks):
    f = w.O / "days" / f"{w.jo.name(k)}.pkl"; d = pd.read_pickle(f) if f.exists() else w.bt.book_days(w.up.record_dir(w.jr.ROWS[k]), w.cn.common_record_coins()).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]]; m = w.missing(k); o.append((d if m is None else pd.concat([d, m])).reset_index().assign(strategy=w.jo.name(k)))
y = pd.concat(o)[["strategy", "coin", "day", "ret", "prev_pos", "turn"]]; g = w.O / "compact.csv.gz"; y.to_csv(g, index=False, float_format="%.6g"); print("compact copy:", len(ks), "strategies,", len(y), "rows,", round(g.stat().st_size / 1e6, 1), "MB")
