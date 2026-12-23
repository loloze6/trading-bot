"""Shares every belief's signal and the machine's, failed ones too, in the common format (fast.share_signal), to 2021: share/signals/. `hours` is empty for a belief that lasts as long as its condition (its row with way 0 ends it). No market result is computed here."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import beliefs as B, shapes as M; from beliefs import fast
def belief(v): n, b = v; px = fast.panel(b); return f"{n}_{b}", fast.share_signal(f"{n}_{b}", B.signals(n, px)[0], px, B.HOLD.get(n, 20) * fast.H[b] if n in B.EVENT or n == "rotation" else float("nan"), folder=HERE / "share")
def shape(v): k, b = v; w = M.DATA[b][0]; return f"{k}_{b}", fast.share_signal(f"{k}_{b}", M.position(w, M.decide(k, b, M.DATA), M.PX[b]), M.PX[b], M.F * fast.H[b], folder=HERE / "share")
if __name__ == "__main__":
    M.load()
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(belief, B.VARIANTS)) + list(ex.map(shape, [(k, b) for b in M.BARS for k in ("alike_own", "alike_all", "groups")]))
    print(len(R), "signals,", sum(n for _, n in R), "changes")
