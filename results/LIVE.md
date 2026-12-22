# Daily record (generated)

Forecast days scored: 140. Resolved rows: 26792. Pending (logged, outcome not yet observed): 208.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 6 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    137 |         0.1062 | 0.3298 |  0.4693 |  0.8695 |                 0.2252 |      0.1933 |      0.3218 |
| gbm                  |    140 |         0.1088 | 0.334  |  0.4328 |  0.8234 |                 0.2132 |      0.1903 |      0.3326 |
| sarima               |    140 |         0.1154 | 0.3564 |  0.5638 |  0.911  |                 0.1612 |      0.2225 |      0.22   |
| har_seasonal         |    140 |         0.1217 | 0.384  |  0.4601 |  0.877  |                 0.1191 |      0.2341 |      0.1792 |
| har                  |    140 |         0.1246 | 0.3933 |  0.489  |  0.8824 |                 0.1091 |      0.2378 |      0.1664 |
| prophet              |    140 |         0.1306 | 0.3937 |  0.5027 |  0.8437 |                 0.0415 |      0.2787 |      0.0227 |
| persistence          |    140 |         0.1406 | 0.4399 |  0.5271 |  0.9074 |                 0      |      0.2852 |      0      |
| seasonal_persistence |    140 |         0.153  | 0.4727 |  0.4747 |  0.8767 |                -0.121  |      0.3097 |     -0.0924 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 60 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1123.

Matched on the 136 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.18 to 0.31) and 0.32 on the day-level error (0.19 to 0.46). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

