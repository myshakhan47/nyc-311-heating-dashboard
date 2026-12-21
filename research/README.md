# Did the mix of requests explain the rise in missing closure dates?

**Very little of the gap disappears when we hold the mix constant.** Across five boroughs, 3.26% of requests lacked a closure date in 2025–26. Applying the earlier season’s mix of boroughs and months brings that figure to 3.22%, still well above 1.51% in 2024–25.

![Observed and adjusted missing closure dates](comparison.svg)

## What a reporting team should do

Publish the coverage rate alongside any time-to-close KPI. Before comparing teams, check whether records without closure dates differ systematically from the records that enter that KPI. Audit the Bronx first, then Manhattan. Only 18 of 40 matched groups saw an increase, so the citywide change hides considerable variation.

| Request population | 2024–25 | 2025–26 | 2025–26 at earlier weights | Adjusted gap |
|---|---:|---:|---:|---:|
| Five boroughs | 1.512% | 3.262% | 3.223% | +1.711 pp |
| Excluding the Bronx | 1.761% | 2.267% | 2.213% | +0.452 pp |

The second row repeats the calculation after removing the Bronx and recomputing the weights. A smaller gap remains. This sensitivity check does not identify the cause.

## How to reproduce the result

Run `python research/analyze.py` from the repository root. [Python](analyze.py) loads the [December 15 snapshot](../311_month_borough.csv) into SQLite, checks totals and runs the [matched query](matched.sql). [Download the 40 matched rows](matched.csv).

1. Match October to October, November to November and so on through May within each borough. Exclude one unspecified request per season. Neither lacked a date.
2. For each group, multiply the later missing-date share by the earlier request count. The last CSV column is this expected count and may be fractional.
3. Sum the expected counts and divide by 280,426 earlier requests. Compare with 4,241 / 280,426 and 11,149 / 341,823. The adjustment changes the later estimate by about 0.04 percentage points.

**Limits.** The two seasons had different time to accumulate closures before extraction. Holding calendar month and borough constant leaves differences in follow-up, reporting practices, building mix and repeat requests. Administrative dates cannot establish when heat returned.

## Historical context from a separate source

The NYC Comptroller’s [Turn Up the Heat](https://comptroller.nyc.gov/reports/turn-up-the-heat/) table on complaints, violations and buildings supplies the [five historical seasons](historical.csv). Figures are transcribed from the table, with one row per October–May season.

| Season | Heat complaints | Buildings with complaints | Complaints per reporting building |
|---|---:|---:|---:|
| 2017–18 | 192,512 | 32,092 | 6.00 |
| 2018–19 | 183,534 | 29,247 | 6.28 |
| 2019–20 | 148,279 | 25,521 | 5.81 |
| 2020–21 | 155,176 | 27,132 | 5.72 |
| 2021–22 | 135,041 | 25,540 | 5.29 |

Multiple complaints can come from the same building. The historical table concerns heat complaints, while the current extract covers the combined heat and hot water category. Keep the series separate. Violations and complaints count different events and cannot be paired from totals alone.

## Next research test

Would borough comparisons change if we counted one reporting building per day instead of every request? Start with a small pilot, check building identifier coverage by borough and month, and compare request counts with building-day and building-week counts on the same eligible records. Report rank changes and excluded shares. A building-day can combine separate incidents or split a prolonged outage. Publish only aggregates.

For closure comparisons, separately measure the share with a valid closure recorded within 30 days of creation among requests with at least 30 days of follow-up. This requires timestamps beyond the current aggregates. Neither test is complete.
