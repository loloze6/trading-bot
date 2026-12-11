---
idea: 066-02_falling-agitated-fortnight-rise-fades
brief: 066_falling-agitated-two-week-moves-reverse
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 9b3430d1596d
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's 14-day rise, measured against its 30-day daily swing, in a falling agitated market -> kept: the 14-day return over the 30-day daily return swing, rises only; the regime is added by code.
- Comparison: the larger the rise in swing units, the larger the fall -> kept: the short position is graded by the swing-scaled rise.
- Outcome: the price falls over the next 5 days -> kept: a short held 5 daily bars.
- Verdict transfer: yes: the test shorts exactly the swing-scaled 14-day rise, in the named regime, over the stated 5 days.
Forecast: The indicator is VolatilityScaledReturnComponent with period 14 and vol_period 30. It is the 14-day return divided by the 30-day standard deviation of daily returns times sqrt(14), so it counts the rise in usual 14-day swings. The forecast first standardises it (window 60, min_periods 20). It then keeps only rises (clip at min 0) and negates the result. The forecast is 0 after a 14-day fall or a flat move. It is negative after a rise, and the short grows in proportion to the size of the rise in swing units, up to the cap. It never goes long. It applies only on falling agitated bars, a regime the code adds.
Config: 066-02_falling-agitated-fortnight-rise-fades_1d_config.json
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is regime bars with a forecast below 0, on each window's non-overlapping 5-bar grid. On these bars, regress the coin's 5-bar forward return minus the coin's mean 5-bar return over all windows (its drift) on the forecast's absolute size. The measure is the slope and its t.
- Supporting check: On the same cases, the mean drift-adjusted 5-bar return must be below 0. Equivalently, the short's mean gain before costs, net of the coin's drift, is above 0.
- Confirm: The slope has t ≤ -2, so larger swing-scaled rises are followed by larger drift-adjusted falls. The supporting check must also pass.
- Reject: Either of these rejects the idea: - The slope has t ≥ +2, so larger rises are followed by larger further rises. - The mean drift-adjusted 5-bar return of the cases has t ≥ +2, so rises continue.
- Inconclusive: Any slope t between -2 and +2 is inconclusive. A slope t ≤ -2 with the supporting check failing is also inconclusive. So is any result from fewer than 30 non-overlapping cases across all coins and windows.
