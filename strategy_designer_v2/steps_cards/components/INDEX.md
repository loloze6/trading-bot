# Components: one line per wish answered (run | plan id | wish | answer)

night_005_run | 005-01_bearish-rsi-divergence-giveback_1d | RsiDivergenceComponent | cannot build: The wished value is 0 on every bar whose close is not a 30-bar high. It jumps to the full RSI gap (RSI at the earlier peak minus RSI now) as soon as the close edges past the prior high, so it is an on/off event pulse, not a measure that grows continuously (rule 3); the gap is graded only inside the event. No exact graded form of "bearish RSI divergence at a new high" follows from the wish, so the research step should restate it as a continuous measure (for example the RSI gap on every bar, with nearness to the 30-bar high in a separate regime rule) before it can be built.
night_005_run | 005-02_bullish-rsi-divergence-rebound_1d | RsiLowDivergence | built: RsiChangeFromPriorLowComponent {"exclude": 3, "lookback": 30, "rsi_period": 14, "rsi_window": 100}
night_006_run | 006-04_upside-squeeze-break-continuation_1d | RangeCompressionRatioComponent | built: RangeCompressionRatioComponent {"long_period": 100, "short_period": 20}
night_006_run | 006-05_downside-squeeze-break-continuation_1d | RangeCompressionRatio | exists: RangeCompressionRatioComponent {"long_period": 100, "short_period": 20}
night_012_run | 012-01_liquidation-flush-rebound_1d | VolumeRatioComponent | exists: VolumeRatioComponent {"period": 30}
night_012_run | 012-02_volume-burst-fall-reversal_1d | VolumeRatioComponent | exists: VolumeRatioComponent {"period": 30}
night_012_run | 012-03_lower-wick-flush-recovery_1d | VolumeRatioComponent | exists: VolumeRatioComponent {"period": 30}
night_012_run | 012-04_flush-depth-retracement-size_1d | LowerWickShareComponent | built: LowerWickShareComponent {}
night_012_run | 012-01_liquidation-flush-rebound_1d | LowerWickComponent | built: LowerWickPercentComponent {}
night_012_run | 012-03_lower-wick-flush-recovery_1d | LowerWickShareComponent | built: CloseLocationInRangeComponent {}
night_012_run | 012-04_flush-depth-retracement-size_1d | VolumeRatioComponent | built: VolumeRatioComponent {"exclude_current": 1, "period": 20}
night_012_run | 012-04_flush-depth-retracement-size_1d | OpenToLowDropComponent | built: OpenToLowDropComponent {}
night_013_run | 013-01_nearness-to-high-predicts-gains.d1_gain-concentrated-at-the-high_1d | ConvexHighProximityComponent | built: ConvexHighProximityComponent {"period": 365, "power": 2.0}
night_rsi_run | 010-01_rsi-above-share-continuation_1d | RSIShareAboveMidline | built: RsiAboveMidlineShareComponent {"period": 14, "rsi_window": 100, "window": 30}
night_rsi_run | 010-02_rsi-below-share-continuation_1d | RsiTimeBelowMidlineComponent | exists: RsiAboveMidlineShareComponent {"period": 14, "window": 30}
night_rsi_run | 010-03_rsi-above-streak-continuation_1d | RsiMidlineAgeComponent | built: RsiMidlineAgeComponent {"max_bars": 60, "period": 14, "rsi_window": 100}
night_rsi_run | 010-04_rsi-below-streak-continuation_1d | RsiMidlineAgeComponent | built: RsiMidlineAgeComponent {"max_bars": 60, "period": 14, "rsi_window": 100, "tie_side": "above"}
night_rsi_run | 010-05_rsi-above-share-reversal_1d | RsiTimeAboveMidlineComponent | exists: RsiAboveMidlineShareComponent {"period": 14, "window": 30}
night_rsi_run | 010-06_rsi-below-share-reversal_1d | RsiTimeBelowMidlineComponent | built: RsiAboveMidlineShareComponent {"period": 14, "rsi_window": 100, "side": "below", "window": 30}
night_rsi_run | 010-07_rsi-above-streak-reversal_1d | RsiMidlineAgeComponent | exists: RsiMidlineAgeComponent {"max_bars": 60, "period": 14, "rsi_window": 100, "tie_side": "below"}
night_rsi_run | 010-08_rsi-below-streak-reversal_1d | RsiSideAgeComponent | exists: RsiMidlineAgeComponent {"max_bars": 60, "period": 14, "rsi_window": 100, "tie_side": "below"}
night_013_run | 013-01_nearness-to-high-predicts-gains.d1_gain-concentrated-at-the-high_1d | HighProximityMomentumComponent | built: HighProximityMomentumComponent {"period": 365, "power": 2.0, "return_period": 30}
night_013_run | 013-01_nearness-to-high-predicts-gains.d2_nearness-with-rising-month.g2_rising-volume-precedes-gains_1d | VolumeRatioComponent | built: VolumeRatioComponent {"centred": 1, "period": 30, "short_period": 5}
night_013_run | 013-01_nearness-to-high-predicts-gains.d2_nearness-with-rising-month.g1_deep-drawdown-rebound-in-downtrends.g2_volume-surge-precedes-gains_1d | VolumeRatioComponent | exists: VolumeRatioComponent {"centred": 1, "exclude_current": 0, "period": 20, "short_period": 1}
night_013_run | 013-01_nearness-to-high-predicts-gains.d2_nearness-with-rising-month.g1_deep-drawdown-rebound-in-downtrends.g1_two-week-momentum-continuation.g2_break-of-30-day-high_1d | PriorHighBreakoutDistance | built: DistanceFromHighComponent {"exclude_current": 1, "period": 30, "source": "high"}
night_013_run | 013-02_follow-through-stronger-near-high_1d | HighAnchoredMomentumComponent | built: HighProximityMomentumComponent {"period": 365, "power": 1.0, "proximity": "ratio", "return_period": 30}
night_013_run | 013-03_breakout-above-high-continues_1d | DistanceAbovePriorHighComponent | exists: DistanceFromHighComponent {"exclude_current": 1, "period": 20, "source": "close"}
night_013_run | 013-04_heavy-volume-below-high-breakout_1d | VolumeRatioComponent | exists: VolumeRatioComponent {"centred": 1, "period": 90, "short_period": 10}
night_013_run | 013-06_breakout-volume-drives-continuation_1d | VolumeRatio | exists: VolumeRatioComponent {"period": 90}
night_013_run | 013-01_nearness-to-high-predicts-gains.d2_nearness-with-rising-month.d1_nearness-with-rising-week.g1_short-high-break-on-volume_1d | VolumeRatioComponent | exists: VolumeRatioComponent {"centred": 1, "exclude_current": 0, "period": 30, "short_period": 1}
night_013_run | 013-01_nearness-to-high-predicts-gains.d2_nearness-with-rising-month.d2_nearness-without-the-short-side.e1_heavy-volume-rising-follow-through_1d | RelativeVolumeComponent | exists: VolumeRatioComponent {"centred": 1, "exclude_current": 0, "period": 20, "short_period": 1}
night_013_run | 013-01_nearness-to-high-predicts-gains.d2_nearness-with-rising-month.d3_nearness-strongest-when-calm_1d | CalmScaledDistanceFromHigh | built: HighProximityVolatilityRatioComponent {"period": 365, "vol_lookback": 365, "vol_period": 20}
night_013_run | 013-01_nearness-to-high-predicts-gains.d2_nearness-with-rising-month.d2_nearness-without-the-short-side.e3_falling-month-keeps-falling.g1_heavy-volume-precedes-gains_1d | RelativeVolumeComponent | built: VolumeRatioComponent {"log": 1, "period": 30}
night_013_run | 013-01_nearness-to-high-predicts-gains.d2_nearness-with-rising-month.d2_nearness-without-the-short-side.g1_next-day-rebound-after-sharp-falls.g1_rebound-grows-with-volatility_1d | VolRankedFallRebound | built: VolatilityRankedFallComponent {"lookback": 120, "vol_period": 20}
night_run | 003-01_thin-volume-rise-reverses_1d | RelativeVolumeComponent | exists: VolumeRatioComponent {"log": 1, "period": 30}
night_run | 003-02_thin-volume-drop-rebounds_1d | VolumeRatioComponent | exists: VolumeRatioComponent {"log": 1, "period": 30}
night_run | 003-03_heavy-volume-rise-continues_1d | VolumeRatioComponent | exists: VolumeRatioComponent {"period": 30}
night_run | 003-04_heavy-volume-drop-continues_1d | VolumeRatioComponent | exists: VolumeRatioComponent {"exclude_current": 1, "period": 30}
night_run | 011-01_weekend-rise-reverses-monday.g2_heavy-volume-falls-reverse_1d | volume_ratio | exists: VolumeRatioComponent {"period": 60}
night_run | 011-01_weekend-rise-reverses-monday.g2_heavy-volume-falls-reverse_1d | volume_weighted_fall | built: VolumeWeightedScaledReturnComponent {"vol_period": 20, "volume_period": 30}
night_run | 011-01_weekend-rise-reverses-monday.g1_volatile-day-selloffs-bounce-next.g1_falls-closing-near-low-bounce_1d | CloseLocationComponent | built: CloseLocationInRangeComponent {"reference": "high"}
night_run | 011-01_weekend-rise-reverses-monday.g1_volatile-day-selloffs-bounce-next.g1_falls-closing-near-low-bounce_1d | DownMoveCloseLocationComponent | built: FallCloseLocationComponent {"vol_period": 60}
night_run | 011-01_weekend-rise-reverses-monday.b1_weekend-fall-reverses-monday.g2_heavy-volume-fall-rebounds_1d | RelativeVolumeToMedian | built: VolumeRatioComponent {"exclude_current": 1, "period": 20, "statistic": "median"}
night_run | 011-01_weekend-rise-reverses-monday.b1_weekend-fall-reverses-monday.b1_weekend-move-reverses-three-days_1d | LaggedVolatilityScaledReturnComponent | built: VolatilityScaledReturnComponent {"lag": 1, "period": 1, "vol_period": 20}
night_run | 011-01_weekend-rise-reverses-monday.b1_weekend-fall-reverses-monday.g1_high-volatility-fall-reversal.g1_sunday-move-reverses-monday_1d | VolumeWeightedScaledReturn | exists: VolumeWeightedScaledReturnComponent {"vol_period": 20, "volume_period": 20}
night_run | 011-01_weekend-rise-reverses-monday.b1_weekend-fall-reverses-monday.g1_high-volatility-fall-reversal.g1_sunday-move-reverses-monday_1d | RelativeVolume | exists: VolumeRatioComponent {"period": 30}
night_run | 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.g1_weekend-day-one-day-reversal.g1_high-volume-weekend-moves-reverse_1d | VolumeWeightedScaledReturn | exists: VolumeWeightedScaledReturnComponent {"vol_period": 20, "volume_period": 20}
volume_run | 012-01_liquidation-flush-rebound_1d | LowerWickComponent | exists: LowerWickComponent {"relative_to": "range"}
volume_run | 012-03_lower-wick-flush-recovery_1d | LowerWickShareComponent | exists: CloseLocationInRangeComponent {"reference": "low"}
volume_run | 012-04_flush-depth-retracement-size_1d | LowerWickComponent | exists: LowerWickComponent {"relative_to": "range"}
volume_run | 012-04_flush-depth-retracement-size_1d | OpenToLowDropComponent | exists: OpenToLowDropComponent {}
volume_run | 013-01_nearness-to-high-predicts-gains.d2_nearness-with-rising-month.g2_rising-volume-precedes-gains_1d | VolumeMeanRatio | exists: VolumeRatioComponent {"period": 30, "short_period": 5}
volume_run | 013-04_heavy-volume-below-high-breakout_1d | VolumeMeanRatio | exists: VolumeRatioComponent {"period": 90, "short_period": 10}
volume_run | 003-03_heavy-volume-rise-continues_1d | volume-weighted rise | exists: VolumeWeightedScaledReturnComponent {"vol_period": 20, "volume_period": 30}
volume_run | 011-01_weekend-rise-reverses-monday.b1_weekend-fall-reverses-monday.g2_heavy-volume-fall-rebounds_1d | VolumeToMedianRatio | exists: VolumeRatioComponent {"exclude_current": 1, "period": 20, "statistic": "median"}
volume_run | 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.g1_weekend-day-one-day-reversal.g1_high-volume-weekend-moves-reverse_1d | VolumeWeightedScaledReturnComponent | exists: VolumeWeightedScaledReturnComponent {"vol_period": 20, "volume_period": 20}
night_013_run | 013-05_longer-stall-bigger-breakout_1d | StallUnderHighCountComponent | built: StallUnderHighCountComponent {"band": 10.0, "period": 365, "window": 60}
night_006_run | 006-05_downside-squeeze-break-continuation_1d | DistanceBelowPriorLow | built: DistanceFromHighComponent {"exclude_current": 1, "extreme": "low", "form": "percent", "period": 20, "source": "high"}
night_006_run | 006-05_downside-squeeze-break-continuation_1d | PriorRangeCompressionRatio | built: RangeCompressionRatioComponent {"exclude_current": 1, "long_period": 100, "short_period": 20}
night_006_run | 006-04_upside-squeeze-break-continuation.b1_wide-range-breakout-continuation_1d | RangeWidthRatio | built: RangeCompressionRatioComponent {"form": "width", "long_period": 100, "short_period": 20}
night_run | 011-01_weekend-rise-reverses-monday.d1_weekend-moves-reverse-both-ways.g1_high-volatility-daily-move-reversal.g1_high-vol-down-day-rebound_1d | VolatilityRatioToAverageComponent | built: VolatilityRatioToAverageComponent {"vol_lookback": 60, "vol_period": 20}
night_005_run | 005-02_bullish-rsi-divergence-rebound.g1_volatile-day-move-reversal.g1_calm-regime-daily-move-continuation_1d | RankWeightedScaledMoveComponent | built: RankWeightedScaledMoveComponent {"abs_period": 60, "lookback": 100, "vol_period": 20}
slow_1h_run | 016-01_up-grind-price-continuation_1h | grind-share-of-rise | built: RiseBeyondLargestMovesComponent {"k": 3, "period": 72}
slow_1h_run | 016-02_down-grind-price-continuation_1h | GrindShareOfFallComponent | built: LossShareBeyondLargestComponent {"k": 3, "period": 72}
slow_1h_run | 016-03_up-jump-price-reversal_1h | TopGainsShareOfRiseComponent | built: TopGainsShareOfRiseComponent {"k": 3, "period": 72}
slow_1h_run | 016-04_down-jump-price-reversal_1h | FallConcentrationShare | built: TopLossesShareOfFallComponent {"form": "share", "k": 3, "period": 72}
slow_1h_run | 016-05_up-even-volume-continuation_1h | VolumeEvenness | built: VolumeRatioComponent {"period": 72, "short_period": 72, "short_statistic": "median"}
slow_1h_run | 016-07_up-volume-burst-reversal_1h | VolumeConcentrationComponent | built: TopVolumesShareComponent {"period": 72, "top_k": 3}
slow_1h_run | 016-08_down-volume-burst-reversal_1h | VolumeTopShareComponent | exists: TopVolumesShareComponent {"period": 72, "top_k": 3}
intraday_1h_run | 017-01_presettle-drop-after-uptrend_1h | settlement clock | built: HoursToSettlementComponent {}
intraday_1h_run | 017-02_presettle-rise-after-downtrend_1h | HourOfDayComponent | built: HourOfDayComponent {}
intraday_1h_run | 017-03_postsettle-recovery-after-uptrend_1h | HourOfDayComponent | exists: HourOfDayComponent {}
intraday_1h_run | 017-04_postsettle-decline-after-downtrend_1h | HourOfDayComponent | exists: HourOfDayComponent {}
intraday_1h_run | 017-05_settlement-move-reverses-after_1h | HourOfDayComponent | exists: HourOfDayComponent {}
slow_1h_run | 016-01_up-grind-price-continuation_1h | GrindShareOfRise | built: TopGainsShareOfRiseComponent {"form": "residual", "k": 3, "period": 72}
slow_1h_run | 016-04_down-jump-price-reversal.g1_volatile-regime-daily-move-reversal_1h | VolRatioWeightedScaledReturn | built: VolatilityScaledReturnComponent {"period": 24, "vol_lookback": 720, "vol_period": 168}
night3_4h_run | 019-03_upward-breakout-quiet-continuation_4h | StretchToAverageBarRangeRatio | built: RangeCompressionRatioComponent {"base": "mean_bar_range", "exclude_current": 1, "form": "width", "long_period": 180, "short_period": 12}
night3_4h_run | 019-03_upward-breakout-quiet-continuation_4h | NarrowRangeBreakoutComponent | built: NarrowRangeBreakoutComponent {"base_period": 180, "period": 12}
night3_4h_run | 019-04_downward-breakout-quiet-continuation_4h | StretchRangeToAverageBarRange | built: RangeCompressionRatioComponent {"base": "mean_bar_range", "exclude_current": 2, "form": "compression", "long_period": 180, "short_period": 12}
night3_4h_run | 019-03_upward-breakout-quiet-continuation.b2_large-breakout-in-rising-week_4h | BreakoutInMeanRangesComponent | built: BreakoutInMeanRangesComponent {"base_period": 180, "period": 12}
night3_4h_run | 019-03_upward-breakout-quiet-continuation.d1_breakout-after-quiet-week_4h | QuietWeekNarrowRangeBreakoutComponent | built: NarrowRangeBreakoutRangeRatioComponent {"base_period": 180, "period": 12, "ratio_long_period": 360, "ratio_short_period": 42}
night3_4h_run | 019-03_upward-breakout-quiet-continuation.b2_large-breakout-in-rising-week.e2_pullback-inside-rising-week_4h | PullbackInMeanRangesComponent | built: BreakoutInMeanRangesComponent {"base_period": 180, "period": 12, "side": "below"}
night3_4h_run | 019-04_downward-breakout-quiet-continuation.d1_quiet-breakdown-in-uptrend.b1_quiet-breakdown-more-coins.b1_quiet-breakdown-in-downtrend_4h | NarrowRangeBreakdownComponent | built: NarrowRangeBreakoutComponent {"base_period": 180, "period": 12, "side": "below"}
night3_4h_run | 019-03_upward-breakout-quiet-continuation.d1_breakout-after-quiet-week.b2_breakout-graded-by-quiet-week_4h | MeanBarRangeRatioComponent | built: MeanBarRangeRatioComponent {"long_period": 360, "short_period": 42}
night3_ichimoku_run | 021-01_above-rising-cloud-continues-up_1d | IchimokuCloudPositionComponent | built: IchimokuCloudPositionComponent {"displacement": 26, "kijun_period": 26, "senkou_period": 52, "tenkan_period": 9}
night3_ichimoku_run | 021-01_above-rising-cloud-continues-up_1d | IchimokuCloudSlopeComponent | built: IchimokuCloudSlopeComponent {"displacement": 26, "kijun_period": 26, "lookback": 26, "senkou_period": 52, "tenkan_period": 9}
night3_ichimoku_run | 021-02_below-falling-cloud-continues-down_1d | IchimokuCloudDistanceComponent | built: IchimokuCloudPositionComponent {"displacement": 26, "edge": "nearest", "kijun_period": 26, "senkou_period": 52, "tenkan_period": 9}
night3_ichimoku_run | 021-02_below-falling-cloud-continues-down_1d | IchimokuCloudSlopeComponent | exists: IchimokuCloudSlopeComponent {"displacement": 26, "kijun_period": 26, "lookback": 26, "senkou_period": 52, "tenkan_period": 9}
night3_ichimoku_run | 021-03_thin-cloud-upward-breakout_1d | IchimokuCloudPositionComponent | built: IchimokuCloudPositionComponent {"base": "close", "displacement": 26, "edge": "nearest", "kijun_period": 26, "senkou_period": 52, "tenkan_period": 9}
night3_ichimoku_run | 021-03_thin-cloud-upward-breakout_1d | IchimokuCloudWidthComponent | built: IchimokuCloudWidthComponent {"displacement": 26, "kijun_period": 26, "senkou_period": 52, "tenkan_period": 9}
night3_ichimoku_run | 021-04_thin-cloud-downward-breakdown_1d | IchimokuCloudPositionComponent | exists: IchimokuCloudPositionComponent {"base": "close", "displacement": 26, "edge": "nearest", "kijun_period": 26, "senkou_period": 52, "tenkan_period": 9}
night3_ichimoku_run | 021-04_thin-cloud-downward-breakdown_1d | IchimokuCloudWidthComponent | exists: IchimokuCloudWidthComponent {}
night3_ichimoku_run | 021-03_thin-cloud-upward-breakout_1d | CloudCrossUpAgeComponent | built: IchimokuCloudCrossAgeComponent {"displacement": 26, "kijun_period": 26, "max_bars": 120, "senkou_period": 52, "tenkan_period": 9, "window": 250}
night3_ichimoku_run | 021-04_thin-cloud-downward-breakdown_1d | CloudThinnessBreakBelowComponent | built: IchimokuBelowCloudDistancePerWidthComponent {"displacement": 26, "kijun_period": 26, "senkou_period": 52, "tenkan_period": 9}
night3_ichimoku_run | 021-02_below-falling-cloud-continues-down.b1_slow-cloud-fall-continues_1d | CloudFallGentlenessComponent | built: IchimokuCloudSlopeComponent {"displacement": 26, "form": "proximity", "kijun_period": 26, "lookback": 26, "senkou_period": 52, "tenkan_period": 9}
night3_ichimoku_run | 021-01_above-rising-cloud-continues-up.d1_above-thick-cloud-continues.b1_thin-cloud-short-rise_1d | IchimokuCloudThinness | built: IchimokuCloudWidthComponent {"form": "proximity"}
night3_levels_run | 020-01_resistance-retest-turns-down_1d | TurnDownLevelProximity | built: SwingHighProximityComponent {"period": 90, "power": 1.0, "side": 2}
night3_levels_run | 020-01_resistance-retest-turns-down_1d | TurnDownLevelTouchCount | built: SwingHighClusterCountComponent {"band": 2.0, "form": "count", "period": 90, "side": 2}
night3_levels_run | 020-02_support-retest-bounces-up_1d | SupportTouchCountComponent | built: SwingLowTouchNearnessComponent {"band": 1.5, "fall_period": 5, "period": 90, "side": 2}
night3_levels_run | 020-03_resistance-breakout-continues-up_1d | ResistanceBreakTouchCountComponent | built: ResistanceBreakTouchCountComponent {"band": 2.0, "cross_period": 1, "period": 90, "side": 2}
night3_levels_run | 020-03_resistance-breakout-continues-up_1d | LevelTouchCountComponent | built: SwingHighClusterCountComponent {"band": 2.0, "form": "count", "level": "below", "period": 90, "side": 2}
night3_levels_run | 020-04_support-breakdown-continues-down_1d | SupportTouchCount | built: SwingHighClusterCountComponent {"band": 1.0, "exclude_current": 1, "form": "count", "level": "above", "period": 90, "pivot": "low", "side": 2}
night3_levels_run | 020-04_support-breakdown-continues-down_1d | HeldLevelBreakDepth | built: TouchWeightedSupportBreakDepthComponent {"band": 2.0, "period": 90, "side": 2}
night3_levels_run | 020-03_resistance-breakout-continues-up.b1_resistance-breakout-all-coins.e1_vol-scaled-20-day-high-breakout_1d | VolatilityScaledHighBreakComponent | built: VolatilityScaledDistanceFromHighComponent {"period": 20, "vol_period": 20}
night3_learned_run | 022-01_learned-combined-signal-score_1d | PastPredictivePowerWeightedCompositeComponent | built: PastPredictivePowerWeightedCompositeComponent {"corr_lookback": 365, "high_period": 90, "horizon": 5, "return_period": 28, "reversal_period": 1, "vol_period": 30, "z_window": 365}
night3_learned_run | 022-02_combination-beats-best-single_1d | RelearnedCombinationScore | built: PastPredictivePowerWeightedCompositeComponent {"corr_lookback": 365, "high_period": 90, "horizon": 5, "return_period": 28, "reversal_period": 1, "vol_period": 30, "weighting": "regression"}
night3_learned_run | 022-02_combination-beats-best-single_1d | PastBestSingleSignalScore | built: PastPredictivePowerWeightedCompositeComponent {"corr_lookback": 365, "high_period": 90, "horizon": 5, "return_period": 28, "reversal_period": 1, "vol_period": 30, "weighting": "best", "z_window": 365}
night3_learned_run | 022-03_combined-extremes-larger-moves_1d | PerformanceWeightedSignal | built: PastPredictivePowerWeightedCompositeComponent {"signal": "momentum", "weighting": "single"}
night3_learned_run | 022-04_signal-weights-carry-forward_1d | PastPredictivePowerWeightedSignal | exists: PastPredictivePowerWeightedCompositeComponent {"signal": "momentum", "weighting": "single"}
night3_learned_run | 022-04_signal-weights-carry-forward_1d | TrailingPredictivePower | built: SignalPredictivePowerComponent {"corr_lookback": 365, "horizon": 5, "signal": "momentum"}
night3_learned_run | 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around_1d | centred-power counter-bet | built: ExcessPredictivePowerZComponent {"corr_lookback": 365, "high_period": 90, "horizon": 5, "mean_window": 365, "z_window": 365}
night3_1h_run | 018-02_hourly-breakout-multiday-continuation_1h | VolScaledBreakAboveHighComponent | built: VolScaledBreakAboveHighComponent {"period": 480, "step": 24, "steps": 30}
night3_1h_run | 018-02_hourly-breakout-multiday-continuation_1h | MeanAbsDailyReturnComponent | built: MeanAbsReturnComponent {"period": 24, "window": 720}
night3_1h_run | 018-06_hourly-plunge-multiday-continuation.b1_hourly-plunge-two-day-rebound.b2_plunge-rebound-in-uptrends_1h | PlungeTimesMonthRiseComponent | built: MeanAbsScaledFallTimesRiseComponent {"fall_period": 24, "rise_period": 720, "window": 720}
night3_1h_run | 018-04_hourly-surge-multiday-continuation.d1_surge-near-monthly-high_1h | ProximityWeightedSurgeComponent | built: HighProximityScaledReturnComponent {"period": 720, "power": 2.0, "return_period": 24, "window": 720}
night3_1h_run | 018-05_hourly-plunge-loss-before-close.d1_sharp-dip-in-uptrend-rebounds_1h | DropInMeanAbsDailyMoves | built: MeanAbsScaledReturnComponent {"period": 24, "window": 720}
night3_1h_run | 018-04_hourly-surge-multiday-continuation.d2_post-selloff-surge-fades_1h | ReturnToMeanAbsReturnRatio | exists: MeanAbsScaledReturnComponent {"period": 24, "window": 720}
night3_1h_run | 018-05_hourly-plunge-loss-before-close.d2_ten-day-rebound-after-plunge_1h | DailyDropToMeanAbsDailyReturn | exists: MeanAbsScaledReturnComponent {"period": 24, "window": 720}
intraday_1h_run | 017-05_settlement-move-reverses-after.g1_volatile-coin-short-horizon-dip-rebound_1h | MeanAbsoluteMoveRankComponent | built: MeanAbsoluteMoveRankComponent {"lookback": 720, "period": 168}
night4_volumehour_run | 028-04_low-volume-down-fade.d1_quiet-dip-in-rising-day_1h | FallTimesPriorRise | built: MeanAbsScaledFallTimesRiseComponent {"fall_period": 1, "rise_lag": 1, "rise_period": 24, "window": 720}
night4_fallingbounce_run | 025-01_downtrend-bounce-given-back.d1_bounce-fades-near-lows_1d | LowProximityScaledRiseComponent | built: LowProximityScaledRiseComponent {"period": 90, "vol_period": 20}
night4_panic_run | 027-01_panic-range-multiple-rebound_4h | PanicRangeMultipleComponent | built: FallGatedRangeMultipleComponent {"base_period": 180, "fall_period": 6, "period": 6}
night4_panic_run | 027-04_panic-delayed-recovery-drift_4h | LaggedPanicStretchIntensity | built: ScaledFallRangeMultipleComponent {"lag": 6, "period": 6, "window": 180}
night4_panic_run | 027-01_panic-range-multiple-rebound.d1_panic-inside-volatility-expansion_4h | FallGatedRangeMultipleTimesVolRatio | built: FallGatedRangeMultipleVolatilityRatioComponent {"base_period": 180, "fall_period": 6, "period": 6, "vol_lookback": 360, "vol_period": 42}
night4_panic_run | 027-04_panic-delayed-recovery-drift.d1_panic-premium-after-capitulation_4h | PriorFallGatedPanicComponent | built: PriorFallTimesScaledFallRangeMultipleComponent {"lag": 6, "period": 6, "prior_period": 540, "window": 180}
night4_panic_run | 027-01_panic-range-multiple-rebound.d2_panic-after-rising-week_4h | PanicTimesPriorWeekComponent | built: PriorSlideDiscountedScaledFallRangeMultipleComponent {"lag": 6, "period": 6, "prior_period": 42, "window": 180}
night4_panic_run | 027-02_panic-fall-depth-rebound.d2_confirmed-panic-bounce-continues.b1_panic-bounce-more-coins_4h | LaggedFallGatedRangeMultiple | built: FallGatedRangeMultipleComponent {"base_period": 180, "fall_period": 6, "lag": 6, "period": 6}
night4_range_run | 023-01_flat-range-top-reverts-down_1d | NetMoveToRangeRatio | built: NetMoveToRangeRatioComponent {"period": 30}
night4_range_run | 023-01_flat-range-top-reverts-down_1d | CloseVsHighLowRangeMid | built: DonchianBreakoutComponent {"period": 30, "scaling_factor": 1.0, "source": "high_low"}
night4_range_run | 023-02_flat-range-bottom-reverts-up_1d | NetMoveToRangeRatio | exists: NetMoveToRangeRatioComponent {"period": 30}
night4_range_run | 023-02_flat-range-bottom-reverts-up_1d | HighLowRangeMidpointPosition | built: DonchianBreakoutComponent {"period": 30, "scaling_factor": 1.0, "source": "high_low"}
night4_range_run | 023-03_flatter-range-stronger-reversion_1d | FlatnessWeightedRangeReversion | built: FlatnessWeightedRangePositionComponent {"period": 30}
night4_range_run | 023-03_flatter-range-stronger-reversion_1d | NetMoveToRangeRatio | built: NetMoveToRangeRatioComponent {"period": 30, "source": "close"}
night4_range_run | 023-02_flat-range-bottom-reverts-up.d2_flat-range-slide-continues.b1_trending-range-bottom-snaps-back_1d | HighLowRangePosition | built: DonchianBreakoutComponent {"period": 30, "scaling_factor": 1.0, "source": "high_low"}
night4_range_run | 023-02_flat-range-bottom-reverts-up.d2_flat-range-slide-continues.b2_moderate-flat-range-slide-continues.b1_moderate-flat-range-slide-more-coins_1d | HighLowRangePosition | built: DonchianBreakoutComponent {"period": 30, "scaling_factor": 1.0, "source": "high_low"}
night4_range_run | 023-01_flat-range-top-reverts-down.d2_30-day-trend-continues-five-days.b1_trend-continuation-more-coins.b2_building-trend-continues-five-days_1d | ShareHumpWeightedMomentum | built: RangeShareHumpWeightedReturnComponent {"period": 30}
night4_range_run | 023-01_flat-range-top-reverts-down.d1_flat-top-reverts-after-rise.d1_reversion-only-near-zero-net-move_1d | FlatnessWeightedRangePositionHighLow | built: FlatnessWeightedRangePositionComponent {"period": 30, "source": "high_low"}
night4_range_run | 023-01_flat-range-top-reverts-down.d2_30-day-trend-continues-five-days.d1_young-trend-continues-further_1d | NetMoveRangeAgeComponent | built: NetMoveRangeAgeComponent {"level": 0.5, "max_bars": 30, "period": 30}
night4_range_run | 023-02_flat-range-bottom-reverts-up.d1_flat-range-bottom-turning-up.d1_flat-range-turn-nearing-middle_1d | RangeMidpointProximity | built: DonchianBreakoutComponent {"form": "below_proximity", "period": 30, "source": "high_low"}
night4_range_run | 023-02_flat-range-bottom-reverts-up.d2_flat-range-slide-continues.d1_flat-slide-inside-decline_1d | FallTimesFallComponent | built: FallTimesFallComponent {"long_period": 60, "short_period": 10}
night4_exhaustion_run | 024-02_fading-volume-downrun-rebound-size_4h | DownStreakLossInUsualMovesComponent | built: DownStreakLossInUsualMovesComponent {"max_bars": 180, "window": 180}
night4_exhaustion_run | 024-02_fading-volume-downrun-rebound-size_4h | DownStreakVolumeFadeComponent | built: DownStreakVolumeFadeComponent {"max_bars": 180}
night4_exhaustion_run | 024-03_uprun-volume-fade-depth-giveback_4h | UpStreakScaledGainComponent | built: DownStreakLossInUsualMovesComponent {"max_bars": 180, "side": "up", "window": 180}
night4_exhaustion_run | 024-03_uprun-volume-fade-depth-giveback_4h | StreakVolumeFadeComponent | built: DownStreakVolumeFadeComponent {"side": "up", "statistic": "log_ratio"}
night4_exhaustion_run | 024-04_downrun-volume-fade-depth-rebound_4h | DownStreakScaledLossComponent | exists: DownStreakLossInUsualMovesComponent {"max_bars": 180, "side": "down", "window": 180}
night4_exhaustion_run | 024-04_downrun-volume-fade-depth-rebound_4h | StreakVolumeFadeComponent | exists: DownStreakVolumeFadeComponent {"side": "down", "statistic": "log_ratio"}
night4_exhaustion_run | 024-01_fading-volume-uprun-giveback-size.d1_up-streak-continuation-by-size_4h | UpStreakScaledGain | exists: DownStreakLossInUsualMovesComponent {"max_bars": 180, "side": "up", "window": 180}
night4_exhaustion_run | 024-01_fading-volume-uprun-giveback-size.d1_up-streak-continuation-by-size_4h | StreakGainOverTypicalMove (the same component's divisor) | exists: DownStreakLossInUsualMovesComponent {"max_bars": 180, "side": "up", "window": 180}
night4_exhaustion_run | 024-01_fading-volume-uprun-giveback-size.d2_fading-volume-down-run-rebound_4h | DownStreakScaledLoss | built: DownStreakLossInUsualMovesComponent {"base": "end", "max_bars": 180, "side": "down", "window": 180}
night4_exhaustion_run | 024-01_fading-volume-uprun-giveback-size.d2_fading-volume-down-run-rebound_4h | DownStreakVolumeFade | built: DownStreakVolumeFadeComponent {"side": "down", "statistic": "log_slope"}
night4_exhaustion_run | 024-01_fading-volume-uprun-giveback-size.g1_long-up-run-continues-rising_4h | UpStreakGainInUsualMovesComponent | exists: DownStreakLossInUsualMovesComponent {"base": "start", "max_bars": 180, "side": "up", "window": 180}
night4_exhaustion_run | 024-03_uprun-volume-fade-depth-giveback.d1_up-run-give-back-in-downtrends_4h | UpStreakGainTimesDepthBelowAverageComponent | built: UpStreakGainTimesDepthBelowAverageComponent {"ma_period": 180, "max_bars": 180, "window": 180}
night4_weekend_run | 026-04_thinner-weekend-larger-reversal_1h | WeekendThinVolumeReversal | built: ThinVolumeScaledReturnComponent {"base_far": 168, "base_near": 49, "period": 48, "volume_period": 48, "window": 720}
night4_weekend_run | 026-04_thinner-weekend-larger-reversal_1h | LaggedBaseVolumeRatio | built: VolumeRatioComponent {"exclude_current": 49, "period": 120, "short_period": 48}
night4_weekend_run | 026-02_weekend-drop-reverses-early-week.d1_turbulent-weekend-falls-continue_1h | WeekendVolatilityWeightedReturn | built: RecentToPriorVolatilityWeightedReturnComponent {"base_lag": 48, "base_period": 168, "period": 48, "vol_period": 48}
night4_weekend_run | 026-02_weekend-drop-reverses-early-week.d1_turbulent-weekend-falls-continue.b1_turbulent-weekend-falls-continue_1h | WeekendToPriorWeekVolatilityRatio | built: RecentToPriorVolatilityRatioComponent {"base_lag": 48, "base_period": 168, "vol_period": 48}
short_1d_run | 029-01_failed-breakout-depth-decline_1d | FailedBreakoutDepthComponent | built: FailedBreakoutDepthComponent {"fail_window": 3, "period": 20}
short_1d_run | 029-02_breakout-volume-trapped-decline_1d | FailedBreakoutDepth | built: FailedBreakoutDepthComponent {"fail_window": 4, "period": 20, "source": "high"}
short_1d_run | 029-02_breakout-volume-trapped-decline_1d | FailedBreakoutVolumeRatio | built: FailedBreakoutVolumeRatioComponent {"fail_window": 3, "period": 20, "source": "high", "volume_period": 20}
short_1d_run | 029-03_close-below-breakout-bar-low_1d | BreakoutBarLowBreakDepth | built: FailedBreakoutDepthComponent {"exclude_current": 1, "fail_window": 10, "period": 20, "reference": "breakout_low", "source": "high"}
short_1d_run | 029-03_close-below-breakout-bar-low_1d | BreakoutBarLowBreakDepth (same component) | exists: FailedBreakoutDepthComponent {"reference": "breakout_low"}
short_1d_run | 029-04_breakout-extension-failure-decline_1d | failed-breakout excursion | built: FailedBreakoutExcursionComponent {"fail_window": 4, "period": 20}
short_1d_run | 029-05_failed-breakout-multiday-drift_1d | FailedBreakoutDepthComponent | built: FailedBreakoutDepthComponent {"exclude_current": 1, "fail_window": 3, "lag": 2, "period": 20, "reference": "prior_high", "source": "close"}
short_1d_run | 029-05_failed-breakout-multiday-drift_1d | FailedBreakoutDepthComponent (same component) | exists: FailedBreakoutDepthComponent {"fail_window": 3, "lag": 2, "period": 20, "reference": "prior_high", "source": "close"}
short_1d_run | 029-01_failed-breakout-depth-decline.b1_calm-market-failed-breakout-decline_1d | FailedBreakoutDepthInUsualMoves | built: FailedBreakoutDepthInUsualMovesComponent {"fail_window": 3, "period": 20, "vol_period": 20}
short_1d_run | 029-05_failed-breakout-multiday-drift.b1_volatility-scaled-failed-breakout-depth_1d | FailedBreakoutVolScaledDepth | built: FailedBreakoutDepthInUsualMovesComponent {"exclude_current": 0, "fail_window": 3, "lag": 0, "period": 20, "vol_period": 20}
short_1d_run | 029-01_failed-breakout-depth-decline.d1_thin-volume-failed-breakout-falls_1d | FailedBreakoutThinVolumeComponent | built: FailedBreakoutVolumeRatioComponent {"fail_window": 3, "form": "thin", "period": 20, "source": "close", "volume_period": 20}
short_1d_run | 029-03_close-below-breakout-bar-low.d1_failed-breakout-after-small-run-up_1d | QuietBaseFailedBreakoutDepth | built: BreakoutLowDepthPerRunUpComponent {"fail_window": 3, "period": 20, "rise_period": 20}
short_1d_run | 029-02_breakout-volume-trapped-decline.d2_failed-breakout-in-calm-volatility_1d | FailedBreakoutDepthTimesCalmRatio | built: FailedBreakoutDepthVolatilityRatioComponent {"base_vol_period": 60, "exclude_current": 1, "fail_window": 3, "period": 20, "vol_period": 20}
short_1d_run | 029-03_close-below-breakout-bar-low.d2_return-below-old-high-unstretched_1d | FailedBreakoutPriorReturnComponent | built: FailedBreakoutDepthRunUpDiscountComponent {"fail_window": 10, "period": 20, "rise_period": 20, "window": 120}
short_1d_run | 029-05_failed-breakout-multiday-drift.d2_strong-breakout-failures-recover_1d | FailedBreakoutCloseExcursionComponent | built: FailedBreakoutExcursionComponent {"fail_window": 4, "peak_source": "close", "period": 20}
retest_monday_run | 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline.g1_volatile-weekend-fall-rebound_1d | VolatilityWeightedFallComponent | built: VolatilityWeightedFallComponent {"vol_period": 20}
brief_absorption_run | 030-01_absorption-close-high-rises_1d | BodyToRangeComponent | built: BarBodySizeComponent {"relative_to": "open"}
brief_absorption_run | 030-01_absorption-close-high-rises_1d | VolumeWeightedCloseLocationComponent | built: VolumeWeightedCloseLocationComponent {"volume_period": 20}
brief_absorption_run | 030-02_absorption-close-low-falls_1d | OpenCloseBodyShare | exists: BarBodySizeComponent {"relative_to": "range"}
brief_absorption_run | 030-02_absorption-close-low-falls_1d | VolumeWeightedCloseLocation | exists: VolumeWeightedCloseLocationComponent {"volume_period": 20}
brief_absorption_run | 030-03_heavy-flat-high-close-reverses_1d | BodyFlatnessComponent | built: BarBodySizeComponent {"form": "flatness", "relative_to": "range"}
brief_absorption_run | 030-03_heavy-flat-high-close-reverses_1d | VolumeWeightedCloseLocationComponent | exists: VolumeWeightedCloseLocationComponent {"volume_period": 20}
brief_absorption_run | 030-04_heavy-flat-low-close-reverses_1d | CloseLocationVolumeRatio | built: VolumeWeightedCloseLocationComponent {"exclude_current": 1, "reference": "high", "volume_period": 20}
brief_absorption_run | 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.d2_absorption-in-volatile-markets_1d | VolumeWeightedLowCloseVolatilityRatioComponent | built: VolumeWeightedCloseLocationVolatilityRatioComponent {"vol_lookback": 60, "vol_period": 20, "volume_period": 20}
brief_absorption_run | 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.d1_absorption-rebound-in-stressed-markets_1d | VolatilityRatioWeightedHeavyVolumeFall | built: FallVolumeVolatilityWeightedComponent {"base_vol_period": 120, "vol_period": 20, "volume_period": 20}
brief_absorption_run | 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.d2_absorption-rebound-after-declines_1d | FallVolumeTimesPriorDeclineComponent | built: FallVolumeTimesPriorDeclineComponent {"decline_period": 20, "vol_period": 20, "volume_period": 20}
brief_absorption_run | 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.g2_low-close-rebound-in-volatility_1d | CloseLocationTimesVolatilityComponent | built: CloseLocationTimesVolatilityComponent {"vol_period": 20}
brief_absorption_run | 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.d2_absorption-in-volatile-markets.g1_wide-range-low-close-rebound_1d | CloseDepthBelowDayHighInPriorRangesComponent | built: BreakoutInMeanRangesComponent {"base_exclude_current": 1, "base_period": 20, "high_current": 1, "period": 1, "side": "below"}
retest_learned_run | 022-04_signal-weights-carry-forward.b2_volatility-power-turns-around_1d | ExcessPredictivePowerZ (volatility signal) | built: ExcessPredictivePowerZComponent {"corr_lookback": 365, "horizon": 5, "mean_window": 365, "signal": "volatility", "vol_period": 30, "z_window": 365}
retest_learned_run | 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins.d2_strong-nearness-power-reversals.d1_nearness-power-reversal-long.d1_nearness-reversal-in-uptrends_1d | TrendScaledExcessPowerReversal | built: ExcessPowerReversalTimesMaDistanceComponent {"corr_lookback": 365, "high_period": 90, "horizon": 5, "ma_period": 100, "mean_window": 365, "z_window": 365}
retest_learned_run | 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins.d2_strong-nearness-power-reversals.d1_nearness-power-reversal-long.d1_nearness-reversal-in-uptrends_1d | TrendScaledExcessPowerReversal (the 100-day-mean factor, inside the same product) | exists: MovingAverageDistanceComponent {"average": "sma", "period": 100}
retest_weekend_run | 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue_1h | VolumeRatioWeightedReturnComponent | built: RecentToPriorVolumeScaledReturnComponent {"base_period": 120, "period": 48, "window": 720}
retest_weekend_run | 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d1_saturday-continuation-in-calm-markets.d2_calm-up-saturday-continues-higher_1h | LaggedRiseTimesCalmness | built: RiseTimesVolatilityCalmnessComponent {"lag": 24, "period": 24, "vol_lookback": 8760, "vol_period": 720}
retest_weekend_run | 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d2_large-saturday-moves-continue.b1_sunday-moves-reverse-early-week.d1_sunday-reversal-grows-with-volatility_1h | MeanAbsScaledReturnTimesVolatilityComponent | built: MeanAbsScaledReturnTimesVolatilityComponent {"period": 24, "vol_period": 720, "window": 720}
retest_weekend_run | 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d2_large-saturday-moves-continue.b1_sunday-moves-reverse-early-week.d2_sunday-move-reverses-on-monday.d2_sunday-falls-rebound-early-week_1h | FallInUsualMovesTimesHourlyVolatilityComponent | exists: MeanAbsScaledReturnTimesVolatilityComponent {"period": 24, "vol_period": 720, "window": 720}
retest_weekend_run | 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week.d2_large-saturday-moves-continue.b1_sunday-moves-reverse-early-week.d2_sunday-move-reverses-on-monday.d3_moderate-sunday-moves-reverse-most_1h | CappedScaledReturnTimesVolatilityComponent | built: MeanAbsScaledReturnTimesVolatilityComponent {"cap": 2.0, "period": 24, "vol_period": 720, "window": 720}
night6_streak_run | 031-01_up-streak-length-reversal_1d | UpCloseStreakLength | built: UpCloseStreakLengthComponent {"max_bars": 30}
night6_streak_run | 031-01_up-streak-length-reversal_1d | UpCloseStreakLengthRank | built: UpCloseStreakLengthComponent {"base": "mean_streak", "base_window": 365}
night6_streak_run | 031-03_up-streak-length-continuation_1d | UpStreakLengthRankComponent | built: UpCloseStreakLengthComponent {"base": "rank", "base_window": 365}
night6_streak_run | 031-04_down-streak-length-continuation_1d | DownStreakLengthComponent | built: UpCloseStreakLengthComponent {"side": "down"}
night6_streak_run | 031-04_down-streak-length-continuation_1d | DownStreakLengthRelativeComponent | exists: UpCloseStreakLengthComponent {"base": "mean_streak", "base_window": 365, "max_bars": 365, "side": "down"}
night6_streak_run | 031-02.b1.d2_rebound-graded-by-turbulence_1d | VolatilityRatioWeightedScaledFall | built: VolatilityRatioWeightedScaledFallComponent {"base_vol_period": 60, "vol_period": 10}
night6_streak_run | 031-02.b1.g1_long-up-streaks-keep-rising_1d | UpCloseStreakLength | exists: UpCloseStreakLengthComponent {"base": "none", "max_bars": 30, "side": "up"}
night6_longreversal_run | 031-03.g1.b1.d2.e2.g1.g2_fade-during-volatility-bursts_1d | VolatilityRatioWeightedScaledReturn | built: RecentToPriorVolatilityWeightedReturnComponent {"base_lag": 0, "base_period": 30, "period": 1, "return_scale": "base_std", "vol_period": 5}
night6_indecision_run | 031-01.b1.b2_wide-day-extends-strong-run_1d | RiseTimesRangeMultiple | built: RiseTimesRangeMultipleComponent {"range_period": 20, "rise_period": 5}
night7_panic_run | 037-01_falling-market-wide-day-decline_1d | RangeInReturnStdComponent | built: RangeInReturnStdComponent {"vol_period": 30}
night7_panic_run | 041-01_wide-up-day-next-day-fade_1d | RangeInUsualMovesComponent | exists: RangeInReturnStdComponent {"vol_period": 30}
night7_panic_run | 036-02_range-scaled-rally-continuation_1d | RangeScaledReturnComponent | built: MeanAbsScaledReturnComponent {"base": "mean_relative_range", "period": 3, "window": 30}
night7_steadydecline_run | 037-01_wide-day-fall-next-day-rebound_1d | FallTimesRangeMultiple | built: RiseTimesRangeMultipleComponent {"exclude_current": 1, "range_period": 14, "rise_period": 1, "side": "down"}
night7_steadydecline_run | 035-02_swing-wide-low-close-rebounds_1d | LowCloseRangeInUsualMovesComponent | built: VolatilityScaledDistanceFromHighComponent {"base": "close", "exclude_current": 0, "period": 1, "source": "high", "vol_period": 20}
night7_steadydecline_run | 036-02_fall-vs-range-next-day-rebound_1d | FallInMeanBarRanges | built: BreakoutInMeanRangesComponent {"base_exclude_current": 1, "base_period": 30, "high_current": 0, "period": 1, "side": "below", "source": "close"}
night7_steadydecline_run | 037-02_fall-range-beyond-loss-rebound_1d | FallTimesRangeExcessComponent | built: FallTimesRangeExcessComponent {}
night7_steadydecline_run | 039-02_agitated-range-fall-low-close-rebound_1d | FallInMeanRangesCloseLocationComponent | built: FallCloseLocationComponent {"base": "mean_bar_range", "exclude_current": 1, "vol_period": 30}
night7_chopreversal_run | 043-01_falling-agitated-intraday-drop-rebound_1d | OpenToCloseDropComponent | built: BarBodySizeComponent {"form": "drop", "relative_to": "open"}
night7_chopreversal_run | 044-01_agitated-wide-range-fall-rebound_1d | FallStdScaledRangeMultipleComponent | built: ScaledFallRangeMultipleComponent {"lag": 0, "period": 1, "scale": "std", "window": 30}
night7_rangefail_run | 033-01.b2_beyond-range-close-drift_1d | PriorRangePositionComponent | built: DonchianBreakoutComponent {"exclude_current": 1, "form": "position", "period": 20, "scaling_factor": 1.0, "source": "high_low"}
night7_rangefail_run | 033-02.d2_fresh-upside-break-rises_1d | PriorBreakoutCloseCountComponent | built: PriorBreakoutCloseCountComponent {"period": 20, "window": 20}
pilot_panic_run | 054-01_deep-reclaimed-low-pierce-rebound_1d | PriorLowPierceDepth | built: ReclaimedPriorLowPierceDepthComponent {"period": 30}
pilot_panic_run | 054-02_strong-close-reclaim-rebound_1d | PriorLowPierceDepth | exists: ReclaimedPriorLowPierceDepthComponent {"period": 30}
pilot_panic_run | 054-02_strong-close-reclaim-rebound_1d | ReclaimAboveLowInRange | built: PriorLowReclaimInRangeComponent {"period": 30}
pilot_panic_run | 054-03_deep-pierce-reclaim-continuation_1d | ReclaimedLowPierceDepth | exists: ReclaimedPriorLowPierceDepthComponent {"period": 30}
pilot_panic_run | 054-04_weak-reclaim-low-continuation_1d | ReclaimedLowPierceDepth | exists: ReclaimedPriorLowPierceDepthComponent {"period": 30}
pilot_panic_run | 054-04_weak-reclaim-low-continuation_1d | ReclaimNearnessInRange | built: PriorLowReclaimInRangeComponent {"form": "nearness", "period": 30}
night8_risingagitated_run | 058-02_agitated-rise-swing-scaled-giveback_1d | MovingAverageDistanceInUsualMovesComponent | built: MovingAverageDistanceComponent {"average": "sma", "base": "usual_moves", "period": 20, "vol_period": 20}
night8_risingagitated_run | 068-02_falling-agitated-run-break-fade_1d | PriorDownRunOnUpCloseComponent | built: PriorDownRunOnUpCloseComponent {"max_bars": 30}
night8_fallingcalm_run | 060-01.d2_dry-up-in-moderate-declines_1d | VolumeDryUpTimesFallModerationComponent | built: VolumeDryUpTimesFallModerationComponent {"fall_period": 20, "volume_period": 30}
night8_fallingcalm_run | 060-02.d1.d2.d1_volume-signal-in-deeper-falls_1d | VolumeChangeTimesFallDepth | built: VolumeChangeTimesFallDepthComponent {"fall_period": 20, "volume_period": 30}
night8_choppycalm_run | 058-01_calm-range-top-drifts-down_1d | HighLowRangePosition | built: DonchianBreakoutComponent {"period": 20, "scaling_factor": 1.0, "source": "high_low"}
night8_choppycalm_run | 058-02_calm-range-bottom-drifts-up_1d | HighLowRangePosition | built: DonchianBreakoutComponent {"period": 20, "scaling_factor": 1.0, "source": "high_low"}
night8_choppycalm_run | 058-01_calm-range-top-drifts-down_1d | HighLowRangePositionComponent | cannot build: no answer passed the checks after 3 attempts
night8_choppyagitated_run | 059-01.b1.b1.d1.b1.b1.d1.d1_raw-scaled-rise-four-weeks_1d | centred mean-abs-scaled return | built: MeanAbsScaledReturnComponent {"base": "mean_abs_return", "form": "centred", "period": 7, "window": 30}
night8_fallingagitated_run | 058-01.g2.b1.d2.b1.d2_rises-deep-in-decline-fade_1d | CappedScaledRiseTimesDepthBelowHigh | built: CappedScaledRiseTimesDepthBelowHighComponent {"cap": 1.0, "period": 20, "vol_period": 30}
night7c_rangefail_run | 032-02.b1.e1.e1_tight-range-breakouts-continue_1d | ClosingRangeInUsualMovesComponent | built: ClosingRangeInUsualMovesComponent {"form": "width", "period": 60, "window": 60}
night7c_rangefail_run | 032-02.b1.e1.e2_unextended-breakouts-keep-rising_1d | BreakoutRunUpDiscount | built: BreakoutRunUpDiscountComponent {"period": 60, "rise_lag": 1, "rise_period": 20, "window": 120}
night7c_rangefail_run | 032-01.b1.b1.e2_small-breaks-follow-through_1d | BreakProximityAboveHigh | cannot build: no answer passed the checks after 3 attempts
night7c_rangefail_run | 032-02.b1.e1.e1.e1.e3_first-break-short-follow-through_1d | BreakoutMarginProximityComponent | built: BreakoutMarginProximityComponent {"period": 60}
night7c_chopreversal_run | 032-03_reversal-grows-with-choppiness_1d | ChopWeightedScaledReversal | built: ChoppinessWeightedScaledReversalComponent {"er_period": 30, "period": 7, "vol_period": 30}
night9_fallcalmfade_run | 070-01.b1.b1_calm-decline-depth-fade_1d | PriorDownRunLossOnUpClose | built: PriorDownRunLossOnUpCloseComponent {"base": "percent", "max_bars": 30, "window": 30}
night9_fallcalmfade_run | 074-01.b1_falling-deep-run-break-fade_1d | PriorDownRunLossInUsualMoves | built: PriorDownRunLossOnUpCloseComponent {"base": "std", "window": 30}
night9_fallcalmfade_run | 070-01.g1_calm-decline-long-run-break_1d | DownRunLengthBeyondFirstOnUpCloseComponent | built: PriorDownRunOnUpCloseComponent {"form": "beyond_first", "max_bars": 30}
night9_fallcalmfade_run | 074-01.g1_falling-agitated-scaled-run-break-fade_1d | PriorDownRunLossInUsualMovesComponent | exists: PriorDownRunLossOnUpCloseComponent {"base": "usual_moves", "window": 30}
night9_fallcalmfade_run | 070-01.b1.g1_calm-decline-depth-fade_1d | PriorDownRunLossInUsualMovesOnUpClose | built: PriorDownRunLossOnUpCloseComponent {"base": "usual_moves", "exclude_current": 1, "window": 20}
night9_fallcalmfade_run | 070-01.b1.g2_falling-market-depth-fade_1d | PriorDownRunLossOnUpCloseInUsualMovesComponent | exists: PriorDownRunLossOnUpCloseComponent {"base": "usual_moves", "exclude_current": 1, "window": 20}
night9_fallcalmfade_run | 074-01.b1.d2.g1_up-run-break-dip-rebound_1d | PriorUpRunGainOnDownCloseComponent | built: PriorDownRunLossOnUpCloseComponent {"base": "usual_moves", "exclude_current": 1, "max_bars": 30, "side": "up", "window": 30}
night9_fallcalmfade_run | 074-01.b1.d1.g1_falling-market-rally-break-rebound_1d | PriorUpRunOnDownCloseComponent | built: PriorDownRunOnUpCloseComponent {"side": "up"}
night9_fallcalmfade_run | 070-01.g1.d1_deep-slide-calm-run-break-fade_1d | RunBreakDepthComponent | built: ScaledFallTimesBrokenDownRunComponent {"max_bars": 30, "period": 20, "vol_period": 20}
night9_chopstretch_run | 076-01_agitated-wide-high-close-fades_1d | CloseAboveLowInMeanRangesComponent | built: BreakoutInMeanRangesComponent {"base_exclude_current": 0, "base_period": 20, "extreme": "low", "high_current": 1, "period": 1, "side": "above", "source": "high"}
night9_chopstretch_run | 076-01.b1.b1.b1_falling-agitated-wide-close-fade_1d | CloseAboveMidRangeInMeanRanges | built: CloseFromMidRangeInMeanRangesComponent {"base_period": 20}
night9_fallcalmwide_run | 077-03_choppy-agitated-close-position-reversal_1d | ScaledCloseOffMidRange | built: CloseOffMidRangeInUsualMovesComponent {"vol_period": 30}
night9_chopmonth_run | 077-03_agitated-high-close-later-rise_1d | LaggedCloseLocationInRangeComponent | built: CloseLocationInRangeComponent {"lag": 1, "reference": "low"}
a4_research_run | 060-01.b1.g1_quiet-day-next-fade_1d | ScaledMoveSmallnessComponent | built: ScaledMoveSmallnessComponent {"vol_period": 20}
night10_fallcalmlong_run | 089-01_calm-decline-up-volume-share_1d | UpDayVolumeShare | built: UpDayVolumeShareComponent {"form": "share", "period": 20}
night10_fallcalmlong_run | 089-02_calm-decline-up-down-volume-ratio_1d | UpDownDayMeanVolumeRatio | built: UpDownMeanVolumeRatioComponent {"form": "ratio", "period": 20}
night10_fallcalmlong_run | 089-03_calm-decline-thinning-down-volume_1d | DownDayVolumeFadeRatio | built: DownBarVolumeFadeComponent {"base_period": 20, "short_period": 10}
night10_fallcalmlong_run | 089-03_calm-decline-thinning-down-volume_1d | DownDayVolumeFadeRatio (the same component; its base window B is the comparison) | measures | exists: DownBarVolumeFadeComponent {"base_period": 20, "short_period": 10}
night10_fallcalmlong_run | 089-01.c1_calm-decline-down-volume-exhaustion_1d | DownToUpDayMeanVolumeRatio | exists: UpDownMeanVolumeRatioComponent {"form": "log", "period": 20}
night10_fallcalmlong_run | 089-04.c1_heavy-up-day-volume-rebounds_1d | UpDayVolumeToUsualVolumeComponent | built: UpDayVolumeShareComponent {"base": "mean_volume", "base_period": 60, "period": 20}
night10_fallcalmshort_run | 086-01_down-day-volume-share-drift_1d | DownDayVolumeShareComponent | built: DownDayVolumeShareComponent {"form": "share", "period": 10}
night10_fallcalmshort_run | 060-02_falling-calm-low-to-close-fade_1d | CloseAboveLowInUsualMovesComponent | built: VolatilityScaledDistanceFromHighComponent {"base": "close", "exclude_current": 0, "extreme": "low", "period": 1, "source": "high", "vol_period": 30}
night10_fallcalmshort_run | 086-02_down-up-volume-ratio-drift_1d | DownUpVolumeSkewComponent | built: DownUpVolumeSkewComponent {"form": "centred", "period": 20}
night10_fallagishort_run | 048-01_falling-agitated-wide-rise-giveback_1d | ScaledRiseRangeMultiple | built: ScaledFallRangeMultipleComponent {"lag": 0, "period": 1, "scale": "std", "side": "up", "window": 30}
night10_fallagishort_run | 086-01_upper-shadow-further-fall_1d | UpperWickInMeanRangesComponent | built: UpperWickComponent {"base_period": 30, "exclude_current": 0, "relative_to": "mean_range"}
night10_fallagishort_run | 086-02_rejected-rise-share-fall_1d | OpenRiseGivebackShare | built: OpenRiseGivebackShareComponent {}
night11_riserun_run | 091-03_one-sided-rise-share-reverses_4h | UpBarShareOfRiseComponent | built: UpBarShareOfRiseComponent {"period": 6}
night20261203_r03_run | 098-01_big-rise-high-close-giveback_1d | RiseCloseLocationComponent | built: FallCloseLocationComponent {"base": "std", "exclude_current": 0, "side": "up", "vol_period": 30}
night20261203_r03_run | 097-02_range-widening-precedes-decline_1d | MeanRelativeRangeRatio | built: MeanBarRangeRatioComponent {"form": "expansion", "long_period": 90, "range": "relative", "short_period": 10}
night20261203_r04_run | 096-02_rally-share-of-gap-fades_1d | GapToAverageClosedShare | built: LowToAverageClosedShareComponent {"low_period": 10, "ma_period": 200}
night20261203_r04_run | 096-03_close-near-holders-cost_1d | VwapBelowProximityComponent | built: VwapBelowProximityComponent {"period": 200}
night20261203_r04_run | 081-03_falling-calm-depth-times-high-close-fade_1d | CloseLocationTimesPriorDecline | built: CloseLocationTimesPriorDeclineComponent {"decline_period": 60}
night20261203_r01_run | 096-03_rejection-times-volume-decline_1d | NewHighGatedUpperWickVolumeComponent | built: NewHighGatedUpperWickVolumeComponent {"base_period": 20, "period": 20, "volume_period": 20}
night20261203_r02_run | 096-03_range-top-rejection-decline_1d | PriorHighProbeComponent | built: HighAbovePriorHighComponent {"period": 30}
night20261203_r02_run | 097-03_rise-times-close-height-fade_1d | RiseCloseLocationInMeanRanges | built: FallCloseLocationComponent {"base": "mean_bar_range", "exclude_current": 1, "side": "up", "vol_period": 30}
loop20261203b_r03_run | 102-01_closeness-to-mean-in-swings_1d | SmaProximityInUsualMoves | built: MovingAverageDistanceComponent {"average": "sma", "base": "usual_moves", "form": "proximity", "period": 200, "vol_period": 30}
loop20261203b_r03_run | 102-02_pullback-share-toward-mean_1d | GapToAverageGivenBackShareComponent | cannot build: no answer passed the checks after 3 attempts
loop20261203b_r03_run | 103-02.d1.e1.d1_wide-day-with-strong-momentum_1d | RangeInReturnStdTimesRiseComponent | built: RiseTimesRangeMultipleComponent {"base": "return_std", "exclude_current": 0, "range_period": 20, "rise_period": 20, "side": "up"}
loop20261203b_r03_run | 103-02.d1.e1.d2_wide-day-scaled-by-trend_1d | RangeTimesExcessTrendReturn | built: RiseTimesRangeMultipleComponent {"base": "return_std", "exclude_current": 0, "range_period": 20, "rise_base": "excess_usual_moves", "rise_period": 20, "rise_window": 365, "side": "up"}
loop20261203b_r03_run | 104-02_three-day-range-over-swing-rise_1d | MultiDayRangeInReturnStd | built: RangeInReturnStdComponent {"period": 3, "vol_period": 20}
loop20261203b_r02_run | 102-01_long-lower-shadow-rise_1d | LowerWickMeanRange | built: LowerWickComponent {"base_period": 20, "relative_to": "range"}
loop20261203b_r02_run | 103-01.g1.b1_range-multiple-lift-more-coins_1d | RangeMultiple | exists: RangeCompressionRatioComponent {"base": "mean_bar_range", "exclude_current": 0, "form": "width", "long_period": 20, "short_period": 1}
loop20261203b_r05_run | 102-01_light-volume-pullback-resumes_1d | PullbackToAdvanceVolumeFade | built: PullbackToAdvanceVolumeFadeComponent {"advance_period": 10, "period": 10}
loop20261203b_r05_run | 102-02_thinning-pullback-volume-rebound_1d | VolumeFadeSinceHighComponent | built: PullbackToAdvanceVolumeFadeComponent {"period": 10, "source": "close", "statistic": "log_slope"}
loop20261203b_r05_run | 063-01.d2.e1.e1.e1.e1.e1.e2.e1_recent-big-day-continues_1d | LargestScaledRiseInWindowComponent | built: LargestScaledRiseInWindowComponent {"period": 5, "vol_period": 20}
loop20261203b_r04_run | 102-01_days-since-new-low-rise_1d | BarsSinceNewLowComponent | cannot build: no answer passed the checks after 3 attempts
loop20261203b_r04_run | 102-02_days-since-lowest-close-rise_1d | BarsSinceLowComponent | cannot build: no answer passed the checks after 3 attempts
loop20261203b_r04_run | 103-01_aged-falling-agitated-stretch-rise_1d | FallingAgitatedStretchAgeComponent | built: BelowAverageAgitatedAgeComponent {"lookback_period": 365, "max_bars": 365, "offset": 19, "period": 200, "vol_period": 90}
loop20261203b_r01_run | 102-01_lower-shadow-length-rebound_1d | LowerWickComponent mean_range | built: LowerWickComponent {"base_period": 20, "exclude_current": 0, "relative_to": "range"}
loop20261203b_r01_run | 102-02_intraday-fall-recovery-share_1d | OpenToLowRecoveryShare | built: OpenRiseGivebackShareComponent {"side": "fall"}
loop20261203b_r01_run | 102-03_range-low-sweep-reclaim_1d | ReclaimedPriorLowPierceDepthInMeanRanges | built: ReclaimedPriorLowPierceDepthComponent {"base": "mean_bar_range", "period": 20}
loop20261203b_r01_run | 076-02.b1_wide-day-low-close-rebound_1d | CloseBelowDayHighPercent | built: VolatilityScaledDistanceFromHighComponent {"base": "close", "exclude_current": 0, "extreme": "high", "period": 1, "scale": "percent", "source": "high"}
loop20261203b_r01_run | 103-01.d2_sharp-drop-extending-decline-rebound_1d | ScaledFallTimesPriorDeclineComponent | built: ScaledFallTimesPriorDeclineComponent {"decline_period": 5, "window": 20}
loop20261203b_r01_run | 106-02_down-day-range-push-rebound_1d | DownDayFallInRangeComponent | built: BarFallInWindowRangeComponent {"period": 20}
loop20261203b_r06_run | 102-02_pullback-share-toward-mean_1d | PullbackShareOfHighToAverageGap | built: LowToAverageClosedShareComponent {"cap": "none", "extreme": "high", "low_period": 20, "ma_period": 200, "source": "close"}
loop20261203b_r10_run | 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d | WideLowCloseExcessOverUsualComponent | built: CloseBelowHighExcessOverUsualComponent {"base_period": 20, "usual_period": 60}
loop20261203b_r08_run | 107-01_up-day-share-continuation_1d | UpCloseShare | built: UpBarShareOfRiseComponent {"form": "share", "gate": "none", "period": 6}
loop20261203b_r08_run | 107-03_unusual-up-day-share-rise_1d | UpCloseShareExcessComponent | built: UpBarShareOfRiseComponent {"form": "share", "gate": "none", "long_period": 90, "period": 20}
loop20261203b_r08_run | 107-02.e2_recent-up-close-share-continuation_1d | UpCloseShare | exists: UpBarShareOfRiseComponent {"form": "share", "gate": "none"}
loop20261203b_r07_run | 107-01_light-retest-heavy-low-shrink_1d | LowRetestVolumeShrink | built: PriorLowRetestVolumeShrinkComponent {"band": 2.0, "period": 30}
loop20261203b_r07_run | 107-01_light-retest-heavy-low-shrink_1d | LowBarVolumeHeaviness | built: PriorLowBarVolumeRatioComponent {"period": 30, "volume_period": 30}
loop20261203b_r07_run | 107-02_retest-volume-below-average-rebound_1d | HeavyVolumeLowRetestProximity | built: PriorLowVolumeRatioRetestNearnessComponent {"band": 2.0, "period": 30, "volume_period": 20}
loop20261203b_r07_run | 107-03_heavy-flush-low-retest-rebound_1d | LowDayVolumeRatio | exists: PriorLowBarVolumeRatioComponent {"period": 30, "volume_period": 20}
loop20261203b_r07_run | 107-03_heavy-flush-low-retest-rebound_1d | LowRetestLighterVolume | exists: PriorLowRetestVolumeShrinkComponent {"band": 2.0, "period": 30}
loop20261203b_r07_run | 106-01.b2.d3_recent-deep-fall-holding_1d | LargestFallInWindowComponent | built: LargestScaledRiseInWindowComponent {"base": "percent", "period": 10, "side": "down"}
loop20261203b_r07_run | 109-02_chop-few-closes-above-rises_1d | CloseRankInWindowComponent | built: CloseRankInWindowComponent {"period": 30}
loop20261203b_r09_run | 102-01_days-since-new-low-rise_1d | BarsSinceNewLowComponent | cannot build: no answer passed the checks after 3 attempts
loop20261203b_r09_run | 107-01_climax-volume-fade-rebound_1d | ClimaxVolumeFadeComponent | built: ClimaxVolumeFadeComponent {"base_period": 20, "multiple": 2.0, "window": 4}
loop20261203b_r09_run | 107-01_climax-volume-fade-rebound_1d | ClimaxVolumeMultiple | built: LargestVolumeRatioInWindowComponent {"base_period": 20, "window": 5}
loop20261203b_r09_run | 102-02_days-since-lowest-close-rise_1d | BarsSinceLowestCloseComponent | cannot build: no answer passed the checks after 3 attempts
loop20261203b_r09_run | 107-02_climax-volume-quick-normalisation_1d | ClimaxVolumeMultiple | exists: LargestVolumeRatioInWindowComponent {"base_period": 20, "window": 10}
loop20261203b_r09_run | 107-02_climax-volume-quick-normalisation_1d | ClimaxLowHoldMargin | built: ClimaxLowHoldMarginComponent {"base": "percent", "base_period": 20, "window": 4}
loop20261203b_r09_run | 107-02_climax-volume-quick-normalisation_1d | ClimaxVolumeFadeSpeed | built: ClimaxVolumeNormalisationSpeedComponent {"base_period": 20, "multiple": 2.0, "window": 4}
loop20261203b_r09_run | 105-01_fresh-low-agitated-rebound_1d | BarsSinceLowComponent | built: BarsSinceLowComponent {"max_bars": 30, "period": 30}
loop20261203b_r09_run | 105-02_fresh-lowest-close-rebound_1d | BarsSinceLowestCloseComponent | built: BarsSinceLowComponent {"max_bars": 30, "period": 30, "source": "close"}
loop20261206_r03_run | 110-01_fast-recovery-speed-rise_1d | RecoverySpeedAfterSharpFall | built: RecoverySpeedAfterSharpFallComponent {"k": 2.0, "period": 10, "vol_period": 20}
loop20261206_r03_run | 103-02.d2.b1_wide-day-near-high-more-coins_1d | RangeInUsualMovesNearHighComponent | built: RangeInUsualMovesTimesHighProximityComponent {"period": 20, "vol_period": 20}
loop20261206_r04_run | 107-02_climax-volume-quick-normalisation_1d | ClimaxNormalisationSpeedGraded | built: ClimaxVolumeNormalisationSpeedComponent {"base_period": 20, "form": "log_slope", "hold": 1, "multiple": 2.0, "window": 4}
loop20261206_r02_run | 110-01_old-peak-breakout-age-graded_1d | ClearedPeakAgeComponent | built: ClearedPeakAgeComponent {"period": 60}
loop20261206_r02_run | 110-02.e1_aged-ninety-day-high-clearance_1d | ClearedHighAgeComponent | built: ClearedPeakAgeComponent {"age": "since", "period": 90}
loop20261206_r02_run | 107-03.e1.e1.e1_swing-scaled-climb-above-own-range_1d | SwingScaledReturnZScore | built: VolatilityScaledReturnZScoreComponent {"period": 20, "vol_period": 20, "z_window": 60}
night20261208_r01_run | 114-02_young-fall-bounce-given-back_1d | RiseTimesFallingStateYouth | built: RiseTimesBelowAverageRunYouthComponent {"ma_period": 200, "max_bars": 365, "min_run": 20, "rise_period": 5}
night20261208_r01_run | 114-03.g2.b2_young-decline-bounce-five-days_1d | YoungFallWeightedReturn | built: RiseTimesBelowAverageRunYouthComponent {"form": "signed", "ma_period": 200, "min_run": 20, "rise_period": 10}
night20261208_r02_run | 114-01_smooth-rise-keeps-rising_1d | smooth-rise return | built: EfficiencyWeightedReturnComponent {"period": 28}
night20261208_r02_run | 114-02_smooth-slide-keeps-falling_1d | EfficiencyWeightedReturn | exists: EfficiencyWeightedReturnComponent {"period": 28}
night20261208_r03_run | 114-01_month-end-volume-lifts-start_1d | DaysToMonthEndComponent | built: DaysToMonthEndComponent {}
night20261208_r03_run | 114-01_month-end-volume-lifts-start_1d | SameWeekdayVolumeRatioComponent | built: SameWeekdayVolumeRatioComponent {"step": 7, "weeks": 12}
night20261208_r03_run | 114-02_month-start-volume-lifts-price_1d | DayOfMonthComponent | built: DayOfMonthComponent {}
night20261208_r03_run | 114-02_month-start-volume-lifts-price_1d | SameWeekdayVolumeRatioComponent | exists: SameWeekdayVolumeRatioComponent {"step": 7, "weeks": 12}
night20261210_c2b_run | 122-01_young-deep-fall-rebound_1d | YoungLegDepthInUsualMovesComponent | built: YouthWeightedDepthBelowHighComponent {"max_bars": 20, "period": 20, "vol_period": 30}
night20261210_c2b_run | 122-02_concentrated-fall-share-rebound_1d | LegRecentFallShareComponent | built: LegRecentFallShareComponent {"period": 60, "recent": 3}
night20261210_c2b_run | 122-03_fall-speed-rebound_1d | LegFallSpeedInUsualMovesComponent | built: LegFallSpeedInUsualMovesComponent {"period": 90, "vol_period": 30}
night20261210_c2b_run | 122-02.d1_concentrated-fall-of-real-size_1d | LegRecentFallTimesDepthInUsual3DayMoves | built: LegRecentFallDepthInUsualMovesComponent {"period": 60, "recent": 3, "window": 60}
night20261210_c2b_run | 122-02.d2_burst-ending-a-long-leg_1d | LegAgeBeforeRecentFallComponent | built: BarsSinceLowComponent {"extreme": "high", "form": "age", "max_bars": 3, "period": 60, "source": "close"}
night20261210_c1_run | 123-01_weakness-without-climax-continues_1d | ClimaxWindowMax | built: LargestVolumeTimesRangeRatioInWindowComponent {"base_period": 90, "window": 20}
night20261210_c1_run | 123-01_weakness-without-climax-continues_1d | ClimaxModeratedFall | built: FallDiscountedByLargestVolumeRangeMultipleComponent {"base_period": 90, "fall_period": 20, "window": 20}
night20261210_c1_run | 123-02_weakness-far-from-climax-continues_1d | ClimaxDayAgeComponent | built: BarsSinceLargestVolumeRangeMultipleComponent {"base_period": 90, "window": 60}
night20261210_c1_run | 123-02_weakness-far-from-climax-continues_1d | FallTimesClimaxAgeComponent | built: FallTimesClimaxAgeComponent {"base_period": 90, "fall_period": 20, "window": 60}
night20261210_c1_run | 123-03_drawdown-without-climax-extends_1d | LargestVolumeRangeMultipleInWindow | built: LargestVolumeTimesRangeRatioInWindowComponent {"bars": "down", "base_period": 90, "window": 20}
night20261210_c1_run | 123-03_drawdown-without-climax-extends_1d | DepthBelowHighPerClimaxSize | built: FallDiscountedByLargestVolumeRangeMultipleComponent {"base_period": 90, "fall_period": 60, "reference": "high", "window": 20}
night20261210_c2c_run | 123-01_lower-highs-run-weekly-fall_1d | LowerHighStreakLength | built: UpCloseStreakLengthComponent {"side": "down", "source": "high"}
night20261210_c2c_run | 123-02_lower-highs-count-weekly-fall_1d | LowerHighCountComponent | built: UpBarShareOfRiseComponent {"form": "share", "gate": "none", "period": 10, "side": "down", "source": "high"}
night20261210_c2c_run | 123-03_lower-highs-delayed-fall_1d | LowerHighStreakLengthComponent | built: UpCloseStreakLengthComponent {"lag": 1, "max_bars": 30, "side": "down", "source": "high"}
night20261210_c3_run | 122-01_floor-break-after-long-quiet_1d | QuietSinceLowBreakAgeComponent | built: BarsSinceLowBreakComponent {"max_bars": 120, "period": 20}
night20261210_c3_run | 122-03_floor-break-after-many-tests_1d | FloorTouchCountComponent | built: FloorTouchCountComponent {"band": 1.0, "gate": "none", "period": 20}
night20261210_c3_run | 126-02_calm-uptrend-quiet-run-fade_1d | LowVolumeStreakLength | built: VolumeBelowAverageStreakComponent {"exclude_current": 0, "max_bars": 60, "period": 20}
live_20261214_h016_run | 039-02.d3.b1.b1_wide-day-high-close-next-day-giveback_1d | CloseOffMidRangePercentComponent | built: CloseFromMidRangeInMeanRangesComponent {"base": "percent"}
v8coins_direction_run | 134-01.g1.b1.g1.d1.d1.b1.d1_sharp-fall-shallow-slide_1d | LaggedFallToSlideRatio | built: LaggedFallToSlideRatioComponent {"lag": 2, "vol_period": 20}
v8coins_direction_run | 134-01.g1.b1.g1.d1.d2.b1_fresh-slide-all-coins_1d | SlideAfterSharpFallDiscountedByPriorFallComponent | built: SlideAfterSharpFallDiscountedByPriorFallComponent {"k": 2.0, "lag": 2, "prior_period": 60, "vol_period": 20}
night20261217_market_layer | the market layer (no plan: built with the layer) | MarketMoveComponent | built: MarketMoveComponent {"period": 20}
night20261217_market_layer | the market layer (no plan: built with the layer) | CoinAgainstMarketComponent | built: CoinAgainstMarketComponent {"period": 20}
night20261217_market_layer | the market layer (no plan: built with the layer) | CoinRankAmongCoinsComponent | built: CoinRankAmongCoinsComponent {"period": 20}
n1218_together_run | 133-01_broad-fall-coin-rebounds_1d | OtherCoinsFallShareComponent | built: OtherCoinsFallShareComponent {"period": 3}
n1218_together_run | 133-02_broad-rise-coin-pulls-back_1d | coins rising over period | built: OtherCoinsFallShareComponent {"coins": "all", "form": "centred", "side": "up"}
n1218_together_run | 133-04_lone-fall-continues_1d | OtherCoinsFallShareComponent | exists: OtherCoinsFallShareComponent {"coins": "others", "form": "share", "period": 3, "side": "down"}
n1218_together_run | 133-03.c1_broad-rise-fades-in-chop_1d | CoinsRisingShareOverPeriodComponent | built: OtherCoinsFallShareComponent {"coins": "others", "form": "net", "period": 3, "side": "up"}
night20261217_data_map | the funding series made usable (no plan: built with stage D) | FundingRateComponent (a window) | built: FundingRateComponent {"period": 7}
night20261217_data_map | buying against selling volume made usable (no plan: built with series 2) | TakerBuyShareComponent | built: TakerBuyShareComponent {"period": 7}
night20261217_data_map | the venue's own buying against selling made readable (no plan: the flow theme pointed at the venue, 03:50) | PerpBuyShareComponent | built: PerpBuyShareComponent {"period": 7}
night20261217_data_map | the venue perpetual's liquidations made usable (no plan: built with series 3) | LiquidationShareComponent | built: LiquidationShareComponent {"period": 3}
night20261217_data_map | the venue perpetual's open interest made usable (no plan: built with series 3) | OpenInterestChangeComponent | built: OpenInterestChangeComponent {"period": 7}
night20261217_data_map | US equities made usable (no plan: built with the macro series) | EquityMarketMoveComponent | built: EquityMarketMoveComponent {"period": 20}
night20261217_data_map | crypto's own implied volatility made usable (no plan: built with the DVOL series) | DvolLevelComponent | built: DvolLevelComponent {"period": 5}
night20261217_data_map | US equities' fear made usable (no plan: built with the macro series) | VixLevelComponent | built: VixLevelComponent {"period": 5}
night20261217_data_map | the trade count made readable (the designer's lead from session 5; no plan) | AverageTradeSizeComponent | built: AverageTradeSizeComponent {"period": 3, "base_period": 30}
night20261218_market_raw | the raw layer (no plan: built with the layer) | MarketMoveComponent | built: MarketMoveComponent {"period": 20}
night20261218_market_raw | the raw layer (no plan: built with the layer) | CoinAgainstMarketComponent | built: CoinAgainstMarketComponent {"period": 20}
night20261218_market_raw | the raw layer (no plan: built with the layer) | CoinRankAmongCoinsComponent | built: CoinRankAmongCoinsComponent {"period": 20}
night20261218_market_raw | the raw layer (no plan: built with the layer) | CoinsMovingTogetherComponent | built: CoinsMovingTogetherComponent {"period": 20}
night20261218_market_raw | the raw layer (no plan: built with the layer) | CoinBehindLeadersComponent | built: CoinBehindLeadersComponent {"period": 20}
night20261218_data_on_market_raw | the price of leverage made readable (no plan: built with its feed, the merge of 2026-12-18) | LendingRateLevelComponent | built: LendingRateLevelComponent {"period": 5}
night20261218_data_on_market_raw | US yields made readable (no plan: built with their feeds, the merge of 2026-12-18) | YieldChangeComponent | built: YieldChangeComponent {"period": 20, "maturity": "2y"}
n1217_tradesize_run | 133-02_sustained-large-trades-extend-move_1d | SignedLargeTradeRunStrength | built: MoveSignedTradeSizeRunExcessComponent {"max_bars": 60, "min_run": 3, "period": 30, "return_period": 3}
n1217_tradesize_run | 133-03_small-trade-burst-move-reverts_1d | TradeCountRatioComponent | built: TradeCountRatioComponent {"period": 30}
n1217_tradesize_run | 133-03_small-trade-burst-move-reverts_1d | CrowdBurstReversalComponent | built: SmallTradeBurstScaledReversalComponent {"count_period": 30, "size_period": 30, "vol_period": 30}
n1217_model_run | 133-03_negative-autocorrelation-reversal_1d | AutocorrelationWeightedReversal | built: AutocorrelationWeightedScaledReversalComponent {"period": 60}
n1217_fast4h_run | 137-01_deep-heavy-breakout-joint-continuation_4h | HeavyBreakoutDepthComponent | built: BreakoutInMeanRangesVolumeRatioComponent {"base_period": 30, "period": 6, "volume_period": 30}
n1218_together_run | 133-03.c2.c1_broad-rise-reverts-in-chop_1d | CoinsUpOverPeriodShareComponent | exists: OtherCoinsFallShareComponent {"coins": "all", "form": "share", "period": 20, "side": "up"}
