# Daily record (generated)

Forecast days scored: 134. Resolved rows: 25656. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    131 |         0.1074 | 0.3337 |  0.4679 |  0.8674 |                 0.2241 |      0.1961 |      0.3207 |
| gbm                  |    134 |         0.1098 | 0.3375 |  0.435  |  0.824  |                 0.2138 |      0.1917 |      0.3359 |
| sarima               |    134 |         0.1167 | 0.3613 |  0.5557 |  0.908  |                 0.1608 |      0.2279 |      0.2105 |
| har_seasonal         |    134 |         0.123  | 0.3884 |  0.4543 |  0.8731 |                 0.1186 |      0.2379 |      0.1761 |
| har                  |    134 |         0.1259 | 0.3979 |  0.4832 |  0.8784 |                 0.1082 |      0.2415 |      0.1637 |
| prophet              |    134 |         0.1322 | 0.3978 |  0.4994 |  0.8392 |                 0.0404 |      0.2805 |      0.0285 |
| persistence          |    134 |         0.1421 | 0.4451 |  0.5205 |  0.9045 |                 0      |      0.2887 |      0      |
| seasonal_persistence |    134 |         0.1545 | 0.4777 |  0.4686 |  0.8734 |                -0.1207 |      0.3138 |     -0.0867 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 54 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1152.

Matched on the 131 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.18 to 0.32) and 0.32 on the day-level error (0.18 to 0.46). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

