# Daily record (generated)

Forecast days scored: 129. Resolved rows: 24696. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    126 |         0.1071 | 0.3325 |  0.4735 |  0.87   |                 0.2316 |      0.1923 |      0.3361 |
| gbm                  |    129 |         0.1104 | 0.3398 |  0.4344 |  0.8272 |                 0.2151 |      0.1932 |      0.3332 |
| sarima               |    129 |         0.1176 | 0.3642 |  0.5523 |  0.905  |                 0.1598 |      0.2284 |      0.2116 |
| har_seasonal         |    129 |         0.1236 | 0.3896 |  0.4538 |  0.8708 |                 0.1208 |      0.237  |      0.1817 |
| har                  |    129 |         0.1267 | 0.4    |  0.4832 |  0.8753 |                 0.1094 |      0.2407 |      0.1691 |
| prophet              |    129 |         0.134  | 0.4026 |  0.4948 |  0.8337 |                 0.0343 |      0.2852 |      0.0156 |
| persistence          |    129 |         0.1432 | 0.4483 |  0.5184 |  0.9018 |                 0      |      0.2897 |      0      |
| seasonal_persistence |    129 |         0.1556 | 0.4803 |  0.4687 |  0.8702 |                -0.1213 |      0.3168 |     -0.0938 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 49 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1175.

Matched on the 126 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.26 on the hourly pinball loss (95% interval 0.19 to 0.32) and 0.34 on the day-level error (0.19 to 0.48). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

