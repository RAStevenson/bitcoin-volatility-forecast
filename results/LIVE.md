# Daily record (generated)

Forecast days scored: 119. Resolved rows: 22776. Pending (logged, outcome not yet observed): 192.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    116 |         0.1054 | 0.3277 |  0.4731 |  0.8714 |                 0.2338 |      0.1856 |      0.3401 |
| gbm                  |    119 |         0.1081 | 0.3354 |  0.4345 |  0.8361 |                 0.2208 |      0.1867 |      0.3368 |
| sarima               |    119 |         0.1157 | 0.36   |  0.5511 |  0.9097 |                 0.1618 |      0.2242 |      0.2036 |
| har_seasonal         |    119 |         0.1232 | 0.3896 |  0.4475 |  0.8704 |                 0.112  |      0.236  |      0.1616 |
| prophet              |    119 |         0.1258 | 0.3829 |  0.4989 |  0.8466 |                 0.0813 |      0.2655 |      0.0568 |
| har                  |    119 |         0.1262 | 0.3995 |  0.4776 |  0.8754 |                 0.1016 |      0.2398 |      0.1483 |
| persistence          |    119 |         0.1416 | 0.4443 |  0.5196 |  0.9065 |                 0      |      0.2815 |      0      |
| seasonal_persistence |    119 |         0.1554 | 0.4804 |  0.4653 |  0.8708 |                -0.1341 |      0.3173 |     -0.1272 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 39 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1123.

Matched on the 116 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.26 on the hourly pinball loss (95% interval 0.20 to 0.32) and 0.34 on the day-level error (0.20 to 0.48). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

