# Daily record (generated)

Forecast days scored: 118. Resolved rows: 22584. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    115 |         0.1057 | 0.3287 |  0.471  |  0.8703 |                 0.2314 |      0.1867 |      0.3333 |
| gbm                  |    118 |         0.1083 | 0.3355 |  0.4357 |  0.8355 |                 0.2191 |      0.1856 |      0.3377 |
| sarima               |    118 |         0.1159 | 0.3602 |  0.5516 |  0.9093 |                 0.1605 |      0.224  |      0.2009 |
| har_seasonal         |    118 |         0.1234 | 0.3901 |  0.4463 |  0.8701 |                 0.11   |      0.2357 |      0.1592 |
| har                  |    118 |         0.1263 | 0.4    |  0.4767 |  0.8746 |                 0.0997 |      0.2394 |      0.1458 |
| prophet              |    118 |         0.1263 | 0.3846 |  0.4965 |  0.8453 |                 0.0776 |      0.2672 |      0.0468 |
| persistence          |    118 |         0.1414 | 0.4435 |  0.5208 |  0.9061 |                 0      |      0.2803 |      0      |
| seasonal_persistence |    118 |         0.1557 | 0.4812 |  0.4661 |  0.8697 |                -0.1371 |      0.3198 |     -0.141  |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 38 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1129.

Matched on the 115 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.26 on the hourly pinball loss (95% interval 0.19 to 0.32) and 0.33 on the day-level error (0.20 to 0.47). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

