# Daily record (generated)

Forecast days scored: 139. Resolved rows: 26600. Pending (logged, outcome not yet observed): 208.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 6 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    136 |         0.1065 | 0.3305 |  0.47   |  0.8685 |                 0.2249 |      0.1946 |      0.3203 |
| gbm                  |    139 |         0.109  | 0.3345 |  0.4341 |  0.8225 |                 0.2135 |      0.1907 |      0.334  |
| sarima               |    139 |         0.1157 | 0.3573 |  0.5621 |  0.9103 |                 0.1611 |      0.2237 |      0.2187 |
| har_seasonal         |    139 |         0.122  | 0.3849 |  0.4593 |  0.8762 |                 0.1189 |      0.2354 |      0.178  |
| har                  |    139 |         0.1249 | 0.3943 |  0.4868 |  0.8815 |                 0.1087 |      0.239  |      0.1653 |
| prophet              |    139 |         0.1307 | 0.3937 |  0.503  |  0.8431 |                 0.043  |      0.2775 |      0.0309 |
| persistence          |    139 |         0.1409 | 0.441  |  0.5264 |  0.9067 |                 0      |      0.2864 |      0      |
| seasonal_persistence |    139 |         0.1531 | 0.4732 |  0.4742 |  0.8761 |                -0.1198 |      0.3105 |     -0.0907 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 59 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1129.

Matched on the 135 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.18 to 0.31) and 0.32 on the day-level error (0.18 to 0.46). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

