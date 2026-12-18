# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-01_laggard-catches-up-rising-leaders_1d
- Component: LeadersMoveComponent: the mean, over the leaders, of log(close[t] / close[t-period]), where the leaders are the ceil(n/3) other coins with the largest move over the period, as `CoinBehindLeadersComponent` picks them. It reads the `other_close_<k>` columns of the `other_coins` feed, is signed and unbounded, and grows as the leaders rise more. | measures: situation

## 133-02_laggard-catches-up-falling-leaders_1d
- Component: CoinAheadOfFallersComponent: with `period` (5), the coin's move log(close[t]/close[t-period]) minus the mean move of the third of the other coins with the smallest (most negative) move over the same period (ceil(n/3) of the n other coins with a move), read from `close` and the `other_closes` of the `other_coins` feed; above 0 when the coin held up better than the fallers, growing with the gap | measures: comparison
- Component: FallersMoveComponent: with `period` (5), the mean of log(close[t]/close[t-period]) over the third of the other coins with the smallest move, read from the `other_coins` feed's closes; negative when the fallers fell, larger in size the deeper they fell; used as a regime condition (the fallers fell far) | measures: situation

## 133-04_holdout-keeps-leading-falling-leaders_1d
- Component: FallingLeadersGapComponent: the coin's 5-day log move, log(close[t] / close[t-period]), minus the mean 5-day log move of the third of the other coins with the most negative move (ceil(n / 3) of the n other coins with a move), from `close` and `other_close_<k>`; signed, it grows as the coin fell less than the coins that fell most (positive and larger the wider the gap) | measures: situation

## 133-03.c1_holdout-follows-falling-leaders_1d
- Component: CoinAboveFallersComponent: over `period` bars (5), the coin's log move log(close[t]/close[t-period]) minus the mean log move of the bottom third (ceil(n/3)) of the other coins by move, from `close` and the `other_coins` feed's `other_close_<k>` columns; positive and growing as the coin held up further above the coins that fell most | measures: situation
- Component: FallersMoveComponent: over `period` bars (5), the mean log move of that same bottom third of the other coins, from `other_close_<k>`; negative and growing in size as the weakest coins fall harder, for the regime condition that the leaders fell | measures: situation

## 134-01_agitated-market-rise-carries-coin_1d
- Component: OtherCoinsMoveInCoinSwingsComponent: the sum over the last `period` (5) rows of the mean one-bar log move of the other coins only, the traded coin excluded (from `other_close_<k>`, a coin with no close at a row not counted). It is divided by the coin's usual `period`-bar move: the mean of abs(close[i] / close[i-`period`] − 1) over the last `window` (30) bars, from `close`. It is signed and unbounded: 0 when the other coins were flat, and growing linearly as their joint 5-day rise gets larger against the coin's own usual 5-day swing | measures: situation

## 134-02_agitated-broad-rise-carries-coin_1d
- Component: OtherCoinsRiseShareComponent: from the `other_close_<k>` columns, the share of the other coins of the run's list (the traded coin excluded) with other_close_k[t] > other_close_k[t-`period`] (`period` 5), among the coins with both closes, minus 0.5; it runs from -0.5 to +0.5 and grows as more of the other coins rose over the period; NaN when no other coin counts | measures: situation

## 134-03_agitated-rally-lifts-laggard_1d
- Component: OtherCoinsRiseInCoinSwingsComponent: from `close` and the `other_coins` feed, the mean over the other coins of log(close[t] / close[t-5]) (the traded coin excluded), divided by the coin's own usual 5-day move, the mean of abs(close[i] / close[i-5] - 1) over the last 60 bars; signed, and it grows as the other coins rise more against the coin's usual swing | measures: situation
