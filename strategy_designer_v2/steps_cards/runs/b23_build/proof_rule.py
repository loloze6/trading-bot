"""B23 proof 1: the shared calculation (common/regime.py) against the reference (topics/57_review/regime/round3.py), day
by day, on BTC, ETH, ADA daily. Reads closes only. Why this cannot leak: both read closes up to each day."""
import sys
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(STEPS / "common"), str(STEPS / "topics/57_review/regime")]
import regime as R  # noqa: E402
from round3 import regime as ref, closes  # noqa: E402

for coin in ("BTC", "ETH", "ADA"):
    c = closes(coin)
    want_t, want_b = ref(c)
    got = R.coin_regime(c)
    kt = got.trend != R.UNKNOWN                      # days the shared rule has the trend's history
    kb = got.regime != R.UNKNOWN
    dt = int((got.trend[kt] != want_t[kt]).sum())
    # the reference's combined state: unknown when either is; compared on every day both have the history
    kh = got.agitation.index[R.agitation_age(c).notna()]
    db = int((got.regime.loc[kh] != want_b.loc[kh].fillna(R.UNKNOWN)).sum())
    early_t = int((want_t.notna() & ~kt).sum()); early_b = int((want_b.notna() & (want_b != "unknown") & ~R.agitation_age(c).notna()).sum())
    print(f"{coin}: trend {int(kt.sum())} days compared, {dt} differ; regime {len(kh)} days compared, {db} differ; "
          f"before the rule's history the reference labels {early_t} trend days and {early_b} regime days")
