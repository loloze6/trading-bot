"""Candidate 2, first numbers: the rule of the words, entered at the hour's last price (what the authors' bars give), at the open of the next minute, 1, 5, 15 minutes later; held 60."""
from c_twins import *
n, c, v, k = load(); P25 = {x + "USDT" for x in "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR ZEC XMR CRV AAVE INJ FIL GRT DOGE".split()}
OFF = [0, 1, 5, 15, 60, 61, 65, 75]
def show(tag, **a):
    E = cases(n, c, v, k, **a); m = minute_prices(n, E, OFF); last = c[E.h, E.j]; 
    for t, p in (("hour's close", np.c_[last, m[:, 4]]), ("next minute", m[:, [0, 4]]), ("1 min late", m[:, [1, 5]]), ("5 min late", m[:, [2, 6]]), ("15 min late", m[:, [3, 7]])): y, net = judge(n, E, p); say(f"{tag}, {t}", y, net, E)
    return E, m
if __name__ == "__main__":
    for learn in (90, 365, 30): show(f"top 50, past {learn} d", learn=learn)
    show("ranks 51-100", top=(50, 100)); show("our 20", pool=P25, step=1)
