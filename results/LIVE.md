# Daily record (generated)

Forecast days scored: 143. Resolved rows: 27368. Pending (logged, outcome not yet observed): 208.

Every forecast-log row from an earlier run was committed to git before its target hour completed, except on the 6 days listed in [TIMING.md](TIMING.md).

| model                |   days |   pinball_mean |    mae |   cov50 |   cov90 |   skill_vs_persistence |   day_error |   day_skill |
|:---------------------|-------:|---------------:|-------:|--------:|--------:|-----------------------:|------------:|------------:|
| nhits                |    140 |         0.1062 | 0.3298 |  0.4675 |  0.8681 |                 0.2215 |      0.193  |      0.314  |
| gbm                  |    143 |         0.1085 | 0.3332 |  0.433  |  0.8213 |                 0.2107 |      0.1895 |      0.3269 |
| sarima               |    143 |         0.115  | 0.3547 |  0.5662 |  0.912  |                 0.1604 |      0.2193 |      0.2212 |
| har_seasonal         |    143 |         0.1212 | 0.3826 |  0.463  |  0.8785 |                 0.1183 |      0.2323 |      0.175  |
| har                  |    143 |         0.1241 | 0.3919 |  0.4907 |  0.884  |                 0.108  |      0.236  |      0.1618 |
| prophet              |    143 |         0.1305 | 0.3948 |  0.4994 |  0.844  |                 0.0372 |      0.2811 |      0.0017 |
| persistence          |    143 |         0.1399 | 0.4375 |  0.5294 |  0.9088 |                 0      |      0.2815 |      0      |
| seasonal_persistence |    143 |         0.1525 | 0.4716 |  0.475  |  0.8781 |                -0.1226 |      0.3072 |     -0.0976 |

The hourly columns score each of the 24 target hours. cov50 and cov90 are the shares of hours that landed inside a model's 50% and 90% bands, so for well-sized bands they sit near 0.50 and 0.90. The day columns score the day's average volatility, which could be one input to a position size. day_error is the mean absolute log error of the forecast's 24-hour average against the realized average, over fully resolved days, so lower is better. Each hour's forecast in that average is its expected volatility, the middle of its band raised by the band's spread, because the average of a lopsided quantity sits above its middle and an average of 24 middles would run under the realized average. day_skill is one minus the ratio of that error to the persistence model's on the same days, so a positive value beats persistence and 1 would be a perfect forecast.

The days column is each model's own count of scored days. Models that joined the loop later are averaged over fewer days, so the rows above are not sample-matched.

The table above blends the record before and after the model settings changed on 2026-10-23. On the 63 forecast days scored since the change, gbm leads with a mean pinball loss of 0.1116.

Matched on the 139 fully resolved days that both nhits and persistence forecast, the skill of nhits over persistence is 0.25 on the hourly pinball loss (95% interval 0.18 to 0.31) and 0.31 on the day-level error (0.18 to 0.45). Pinball loss scores the whole low-to-high forecast band, not just its middle, and lower is better. The hourly figure pools the loss over those days, while the table's skill_vs_persistence averages the 24 per-hour skills, each model over its own days. Each interval comes from the day-to-day spread of the gap between the two models' daily scores and treats each day as independent of the last. An interval that stays above zero means that, on these days, the lead over persistence is larger than day-to-day noise would explain.

The figure below is that day-level record for nhits, the current leader: its forecast of each day's average volatility, the average that realized, and the persistence model's own forecast of the same average.

![day by day: forecast, realized, persistence](figures/fig_live_daily.png)

