# Direction, /home/user/trading-bot/trading-bot/portfolios/v8_24coins/portfolio.json

**The need:** the portfolio needs to lose less from its side in its worst falls: today its side loses 73.0 points over the 194 days of its five deepest falls (2016-2021).

**Where:** coins moving on their own, coins in rising agitated markets and more volatile coins.

## Requirements (read by the judge)

| Part | Because (measured) | So the new strategy | Checked by |
|---|---|---|---|
| the side held | it is long when the market falls hard or falls, mostly on coins moving on their own, coins in rising agitated markets and more volatile coins (its side loses 73.0 points in the portfolio's worst falls, 49.7 of them on coins moving on their own) | its side earns in the portfolio's worst falls, on coins moving on their own, coins in rising agitated markets and more volatile coins: a position that gains then (being out only avoids adding loss; a short position, or a long one held only on those falls' rising days) | its side's points on the days of the portfolio's worst falls: above 0 (total, and on coins moving on their own) |
| signals | signals carry -35.2 points of it on coins moving on their own | its signal's position does not lose in the portfolio's worst falls | its signal part's points on the days of the portfolio's worst falls: at least 0 |
| holding periods | holding periods carry -14.8 points of it on coins moving on their own | it does not keep a position after its signal has faded | its holding period part's points on the days of the portfolio's worst falls: at least 0 |
| the trade gate | the trade gate adds no loss on coins moving on their own (+0.3 points) | no requirement | none |

**Explained by (not a requirement):** its strategies keep 77% of their long exposure before the market falls hard or falls.

**Open:** its side (a position that gains in the falls); which property of the signal fails (the data it reads, its length, its threshold, its form): not measured; its signal itself (the research's job).

## The same, in words (read by the research run)

The portfolio's need: the portfolio needs to lose less from its side in its worst falls: today its side loses 73.0 points over the 194 days of its five deepest falls (2016-2021). Where: coins moving on their own, coins in rising agitated markets and more volatile coins. Because it is long when the market falls hard or falls, mostly on coins moving on their own, coins in rising agitated markets and more volatile coins (its side loses 73.0 points in the portfolio's worst falls, 49.7 of them on coins moving on their own), the new strategy: its side earns in the portfolio's worst falls, on coins moving on their own, coins in rising agitated markets and more volatile coins: a position that gains then (being out only avoids adding loss; a short position, or a long one held only on those falls' rising days). Because signals carry -35.2 points of it on coins moving on their own, the new strategy: its signal's position does not lose in the portfolio's worst falls. Because holding periods carry -14.8 points of it on coins moving on their own, the new strategy: it does not keep a position after its signal has faded. Open: its side (a position that gains in the falls); which property of the signal fails (the data it reads, its length, its threshold, its form): not measured; its signal itself (the research's job).
