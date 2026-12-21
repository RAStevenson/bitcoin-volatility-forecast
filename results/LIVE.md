# Daily record (generated)

Forecast days scored: 138. Resolved rows: 26408. Pending (logged, outcome not yet observed): 208.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 5 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    135 |         0.1063 | 0.3301 |  0.4694 |  0.8691 |                 0.225  |      0.1929 |      0.3219 |
| gbm                  |    138 |         0.1088 | 0.3344 |  0.4354 |  0.8227 |                 0.2132 |      0.1896 |      0.334  |
| sarima               |    138 |         0.1157 | 0.3577 |  0.561  |  0.9103 |                 0.16   |      0.2239 |      0.2133 |
| har_seasonal         |    138 |         0.1219 | 0.3846 |  0.4593 |  0.8762 |                 0.1181 |      0.2347 |      0.1757 |
| har                  |    138 |         0.1248 | 0.3943 |  0.4867 |  0.8813 |                 0.1076 |      0.2383 |      0.1628 |
| prophet              |    138 |         0.1307 | 0.3933 |  0.5048 |  0.8432 |                 0.0421 |      0.278  |      0.0235 |
| persistence          |    138 |         0.1407 | 0.4402 |  0.5266 |  0.9073 |                 0      |      0.2847 |      0      |
| seasonal_persistence |    138 |         0.1531 | 0.4733 |  0.4737 |  0.8761 |                -0.1214 |      0.3105 |     -0.0907 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 58 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1125.

Matched on the 134 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.18 to 0.32) and 0.32 on the day-level error (0.18 to 0.46). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

