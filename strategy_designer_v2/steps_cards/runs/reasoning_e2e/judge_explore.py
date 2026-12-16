"""The judge's measure restricted to the layer's window (explore half 2016-2021, no final coin): a diagnostic, not the
judge (its frame is all years)."""
import sys, pandas as pd
sys.path.insert(0, "reasoning/judge/helper"); sys.path.insert(0, "common")
import judge as J, portfolio_book as pb, update as up, coins as coin_rules
END = pd.Timestamp("2021-12-31")
def cut(B):
    day = B.R.index.get_level_values("day"); coin = B.R.index.get_level_values("coin").str[:-3]
    m = (day <= END) & (~coin.isin(coin_rules.FINAL))
    B.R, B.P, B.T = B.R[m], B.P[m], B.T[m]
    B.coin, B.m, B.engine = B.coin[m], B.m[m], B.engine[m]
    B.unit = B.unit[m]
for cand in sys.argv[1:]:
    B = pb.Book(J.ACCOUNT); keys = list(B.weights); w0 = dict(B.weights)
    J.join_candidate(B, cand)
    w = J.rule5(up.cells(B.rows, keys + [cand]), keys + [cand])
    cut(B)
    a = J.evaluate(B, w0, None, pb, "2019-01-01"); b = J.evaluate(B, w, None, pb, "2019-01-01")
    print(cand.split("__")[1][:34].ljust(34), "fall@factors %.4f->%.4f" % (a["factors_fall"], b["factors_fall"]),
          "yearly@acc %.4f->%.4f (%+.2f pts)" % (a["yearly_accepted_all"], b["yearly_accepted_all"], 100 * (b["yearly_accepted_all"] - a["yearly_accepted_all"])),
          "2019-21 %+.2f pts" % (100 * (b["yearly_accepted_judge"] - a["yearly_accepted_judge"])), "helps" if not J.row_helps(b, a) else "does not help")
