"""Proof of the retest's config (runs/REGIME_RETEST_RUN.md): in a rerun record, on every bar outside the idea's trend
regime (the rule recomputed here from the coin's own closes), the strategy holds no target position.
  python3 check_gate.py RECORD_DIR TREND(rising|falling|choppy) BARS_PER_DAY"""
import sys, glob, os
import pandas as pd
rec, trend, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 5, "trading-bot", "local_data")
bar = {1: "1d", 6: "4h", 24: "1h"}[n]
tot = out = bad = inside = held = 0
for cdir in sorted(glob.glob(rec + "/*USD")):
    sym = os.path.basename(cdir)
    px = pd.read_csv(f"{DATA}/kraken_{sym}_{bar}.csv", usecols=["timestamp", "close"])
    px["timestamp"] = pd.to_datetime(px.timestamp).dt.tz_localize(None)
    c = px.drop_duplicates("timestamp").set_index("timestamp").close.astype(float)
    above = c > c.rolling(200 * n).mean()
    run = above.groupby((above != above.shift()).cumsum()).cumcount() + 1
    state = pd.Series("choppy", index=c.index).mask((run >= 20 * n) & above, "rising").mask((run >= 20 * n) & ~above, "falling")
    for f in glob.glob(cdir + "/w*/bars.csv.gz"):
        b = pd.read_csv(f, usecols=["timestamp", "sizing_target_allocation", "regime"])
        b["timestamp"] = pd.to_datetime(b.timestamp).dt.tz_localize(None)
        s = state.reindex(b.timestamp).values
        o = s != trend
        tot += len(b); out += o.sum(); inside += (~o).sum()
        bad += ((b.sizing_target_allocation.abs() > 0) & o).sum()
        held += ((b.sizing_target_allocation.abs() > 0) & ~o).sum()
print(f"{tot} bars; outside the {trend} regime: {out}, of which with a target position: {bad}; inside: {inside}, of which with a target position: {held}")
