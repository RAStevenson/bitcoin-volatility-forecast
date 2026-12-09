# Daily record (generated)

Forecast days scored: 127. Resolved rows: 24312. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    124 |         0.1072 | 0.3327 |  0.4738 |  0.8706 |                 0.2287 |      0.1933 |      0.3239 |
| gbm                  |    127 |         0.1109 | 0.3413 |  0.4314 |  0.8261 |                 0.2093 |      0.1942 |      0.3209 |
| sarima               |    127 |         0.118  | 0.3657 |  0.5499 |  0.9042 |                 0.1548 |      0.2306 |      0.1937 |
| har_seasonal         |    127 |         0.1242 | 0.3915 |  0.4508 |  0.8698 |                 0.1143 |      0.2393 |      0.1633 |
| har                  |    127 |         0.1272 | 0.4016 |  0.4813 |  0.8743 |                 0.1036 |      0.2433 |      0.1492 |
| prophet              |    127 |         0.1349 | 0.4052 |  0.4902 |  0.8314 |                 0.0247 |      0.2881 |     -0.0074 |
| persistence          |    127 |         0.1428 | 0.4464 |  0.5223 |  0.9022 |                 0      |      0.286  |      0      |
| seasonal_persistence |    127 |         0.1561 | 0.482  |  0.4665 |  0.8694 |                -0.1289 |      0.3198 |     -0.1183 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 47 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1190.

Matched on the 124 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.19 to 0.32) and 0.32 on the day-level error (0.18 to 0.47). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

