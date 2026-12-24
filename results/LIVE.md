# Daily record (generated)

Forecast days scored: 142. Resolved rows: 27176. Pending (logged, outcome not yet observed): 208.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 6 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    139 |         0.1063 | 0.33   |  0.4673 |  0.868  |                 0.2221 |      0.1929 |      0.3159 |
| gbm                  |    142 |         0.1088 | 0.3338 |  0.4325 |  0.8215 |                 0.2104 |      0.1896 |      0.3281 |
| sarima               |    142 |         0.1152 | 0.3555 |  0.5655 |  0.9113 |                 0.1603 |      0.2203 |      0.2194 |
| har_seasonal         |    142 |         0.1214 | 0.3829 |  0.4622 |  0.8779 |                 0.1184 |      0.2322 |      0.1772 |
| har                  |    142 |         0.1242 | 0.3921 |  0.49   |  0.8835 |                 0.1084 |      0.2359 |      0.1642 |
| prophet              |    142 |         0.1307 | 0.395  |  0.4997 |  0.8432 |                 0.0374 |      0.2805 |      0.0062 |
| persistence          |    142 |         0.1401 | 0.4382 |  0.5287 |  0.9084 |                 0      |      0.2822 |      0      |
| seasonal_persistence |    142 |         0.1528 | 0.4726 |  0.4739 |  0.8772 |                -0.1235 |      0.3085 |     -0.0997 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 62 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1121.

Matched on the 138 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.18 to 0.31) and 0.32 on the day-level error (0.18 to 0.45). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

