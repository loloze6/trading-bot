"""One recording out of two: where a recorder has a hole, the other's rows are taken. Used by paper.py and patient.py.
- A recorder's hole starts at the LAST row its connection wrote before the break (the break is noticed up to a minute later) and ends at the coin's first best prices after it. Between holes it is sound.
- The sound stretches are laid end to end, each time the one that lasts longest from there; at the change, the new recorder's last known best prices are written at that moment. A time that no recorder covers is a hole for both: a G row.
Why this can't leak: both wrote the same public messages with Kraken's own times; nothing is filled in or guessed."""
import io, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import sim
NAMES = ["t", "coin", "k", "a", "b", "c", "d"]
def load(src, salvage, since=0):
    """every file of a recorder, with the connection that wrote each row; since: ms"""
    d = []
    for f in sorted((sim.CACHE.parent / src).glob("*.csv.gz")):
        if pd.Timestamp(f.name[:8] + " " + f.name[9:11] + ":00").timestamp() * 1000 + 3600000 < since: continue
        d.append(pd.read_csv(io.StringIO(salvage(f)), names=NAMES, low_memory=False).assign(line=f.name.split("_")[2], start=f.name.split("_")[3] if f.name.count("_") > 2 else ""))
    return pd.concat(d, ignore_index=True) if d else None
def stretches(g, line):
    """[(from, to)] where the coin's rows g are sound; line: sorted times of all that connection's rows that are not G"""
    q = g.t[g.k == "Q"].to_numpy(); G = np.sort(g.t[g.k == "G"].to_numpy()); out = []; a = q.min() if len(q) else None
    for x in [*G, None]:
        if a is None: break
        if x is None: out.append((a, line[-1])); break
        if x < a: continue
        i = np.searchsorted(line, x) - 1
        if i >= 0 and line[i] > a: out.append((a, line[i]))
        n = q[q > x]; a = n.min() if len(n) else None
    return out
def stitch(parts):
    """parts: [(coin's rows, stretches)] a recorder -> rows, with a G row where none covers"""
    S = sorted((a, b, i) for i, (_, s) in enumerate(parts) for a, b in s); out = []
    if not S: return None
    now = S[0][0]; end = max(b for _, b, _ in S)
    while now < end:
        can = [(b, i) for a, b, i in S if a <= now and b > now]
        if not can: n = min(a for a, b, _ in S if a > now); out.append(pd.DataFrame([(now, "", "G", 0, np.nan, np.nan, np.nan), (n, "", "G", 0, np.nan, np.nan, np.nan)], columns=NAMES)); now = n; continue
        b, i = max(can); g = parts[i][0]; g = g[g.k != "G"]; last = g[(g.k == "Q") & (g.t <= now)].tail(1).assign(t=now); out += [last, g[(g.t > now) & (g.t <= b)]]; now = b
    return pd.concat(out, ignore_index=True)
def coins(salvage, since=0, srcs=("stream", "stream2")):
    """-> {coin: stitched rows}, time order"""
    P = {}
    for src in srcs:
        X = load(src, salvage, since)
        if X is None: continue
        for _, L in X.groupby("line"):
            # a new start of the recorder is a break too
            st = L[(L.k != "G")].groupby("start").t.min().sort_values().iloc[1:]; line = np.sort(L.t[L.k != "G"].to_numpy())
            for c, g in L.groupby("coin"):
                g = pd.concat([g[NAMES], pd.DataFrame([(t - 1, c, "G", 0, np.nan, np.nan, np.nan) for t in st], columns=NAMES)]) if len(st) else g[NAMES]; g = g.sort_values("t", kind="stable"); P.setdefault(c, []).append((g, stretches(g, line)))
    out = {}
    for c, p in P.items():
        s = stitch(p)
        if s is not None: out[c] = s.assign(coin=c)
    return out
