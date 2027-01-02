# Daily record (generated)

Forecast days scored: 151. Resolved rows: 28904. Pending (logged, outcome not yet observed): 208.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 6 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    148 |         0.1073 | 0.3335 |  0.4591 |  0.8625 |                 0.2191 |      0.1987 |      0.3131 |
| gbm                  |    151 |         0.1089 | 0.3346 |  0.4283 |  0.8175 |                 0.2128 |      0.1911 |      0.3397 |
| sarima               |    151 |         0.1145 | 0.3535 |  0.5674 |  0.9128 |                 0.1697 |      0.2199 |      0.2401 |
| har_seasonal         |    151 |         0.1209 | 0.3821 |  0.4631 |  0.8799 |                 0.1261 |      0.2335 |      0.1929 |
| har                  |    151 |         0.1235 | 0.3901 |  0.4915 |  0.886  |                 0.1179 |      0.2368 |      0.1817 |
| prophet              |    151 |         0.1318 | 0.4009 |  0.4887 |  0.841  |                 0.0328 |      0.2918 |     -0.0085 |
| persistence          |    151 |         0.1408 | 0.4411 |  0.5245 |  0.9083 |                 0      |      0.2893 |      0      |
| seasonal_persistence |    151 |         0.1515 | 0.4691 |  0.4749 |  0.8804 |                -0.1079 |      0.3055 |     -0.0613 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 71 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1120.

Matched on the 147 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.24 on the hourly pinball loss (95% interval 0.18 to 0.30) and 0.31 on the day-level error (0.19 to 0.44). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

