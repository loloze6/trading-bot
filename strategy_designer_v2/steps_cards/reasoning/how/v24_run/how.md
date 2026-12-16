# How, runs/reasoning_layer_v2_test/portfolios/v24_24coins.json

**The need:** the portfolio needs long exposure more clearly lower before the market falls hard or falls than before the market rises hard or rises: today the gap is 0.039 (t -4.1).

| Because (the why) | So the new strategy... | Checked by |
|---|---|---|
| it is long when the market falls hard or falls | does not lose from its side when falls hard or falls: a long that steps aside before those moves, or a short that leans in before them; the side stays open | its side's points (position x the market's move) on those days, at least 0 |
| its strategies keep 77% of their long exposure before the market falls hard or falls | holds clearly less exposure before the market falls hard or falls than before the market rises hard or rises | its own gap (before the opposite moves minus before the costly moves) above 0, |t| at least 2 |
| 54% of that exposure is held by holding periods, which keep 85% of it | leaves when its information changes, not after a fixed holding period | its holding part's gap no worse than its signal's |
| 48% of that exposure is held by signals, which keep 70% of it | has a signal that tells those moves apart, reading information other than the held signals' (dip_in_rise (MeanAbsScaledFallTimesRiseComponent), fall (VolatilityScaledReturnComponent), leg_burst (LegRecentFallDepthInUsualMovesComponent), loc_low (CloseLocationInRangeComponent), month_move (PriceEvolutionComponent), plunge (PriceEvolutionComponent), ret20 (PriceEvolutionComponent), rise14 (PriceEvolutionComponent), rise30_rec (PriceEvolutionComponent), rsi_mom (RSIPullbackComponent), run_depth (PriorDownRunLossOnUpCloseComponent), run_len (PriorDownRunOnUpCloseComponent), sat (VolatilityScaledReturnComponent), scaled_move (RecentToPriorVolatilityWeightedReturnComponent), week (PriceEvolutionComponent), week_ret (PriceEvolutionComponent), weekend_fall (RecentToPriorVolumeScaledReturnComponent), weekend_move (PriceEvolutionComponent), wide_day (MeanBarRangeRatioComponent), width_vs_swing (RangeInReturnStdComponent), wkend_fall (VolatilityScaledReturnComponent)) | its signal's own gap above 0 |
| -2% of the exposure is held by the trade gate | no requirement (-2% of the exposure) | none |

**Open for research:** the signal itself, its information (other than the held signals'), its side.

**The check of a find:** the why chain rerun with the find added: the need's gap wider.
