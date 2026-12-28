# Did the mix of requests explain the rise in missing closure dates?

**Very little of the gap disappears when we hold the mix constant.** Across five boroughs, 3.26% of requests lacked a closure date in 2025–26. Applying the earlier season’s mix of boroughs and months brings that figure to 3.22%, still well above 1.51% in 2024–25.

![Observed and adjusted missing closure dates](comparison.svg)

## What a reporting team should do

Publish the coverage rate alongside any time-to-close KPI. Before comparing teams, check whether records without closure dates differ systematically from the records that enter that KPI. Audit the Bronx first, then Manhattan. Only 18 of 40 matched groups saw an increase, so the citywide change hides considerable variation.

| Request population | 2024–25 | 2025–26 | 2025–26 at earlier weights | Adjusted gap |
|---|---:|---:|---:|---:|
| Five boroughs | 1.512% | 3.262% | 3.223% | +1.710 pp |
| Excluding the Bronx | 1.761% | 2.267% | 2.213% | +0.452 pp |

The second row repeats the calculation after removing the Bronx and recomputing the weights. A smaller gap remains. This sensitivity check does not identify the cause.

## How to reproduce the result

Run `python research/analyze.py` from the repository root. [Python](analyze.py) loads the [December 15 snapshot](../311_month_borough.csv) into SQLite, checks totals and runs the [matched query](matched.sql). [Download the 40 matched rows](matched.csv).

1. Match October to October, November to November and so on through May within each borough. Exclude one unspecified request per season. Neither lacked a date.
2. For each group, multiply the later missing-date share by the earlier request count. The last CSV column is this expected count and may be fractional.
3. Sum the expected counts and divide by 280,426 earlier requests. Compare with 4,241 / 280,426 and 11,149 / 341,823. The adjustment changes the later estimate by about 0.04 percentage points.

**Limits.** The two seasons had different time to accumulate closures before extraction. Holding calendar month and borough constant leaves differences in follow-up, reporting practices, building mix and repeat requests. Administrative dates cannot establish when heat returned.

## Does one month or borough drive the result?

Run [sensitivity.py](sensitivity.py) after analyze.py to regenerate [all 54 estimates](sensitivity.csv). Each exclusion applies to both seasons and recalculates the earlier weights. Gaps use unrounded rates.

| Exclusion | Positive gaps | Smallest adjusted gap | Largest adjusted gap |
|---|---:|---:|---:|
| One month | 8 of 8 | +0.74 pp (February) | +2.48 pp (November) |
| One borough | 5 of 5 | +0.45 pp (Bronx) | +2.59 pp (Brooklyn) |

Of 40 additional checks that excluded a whole borough and a whole month together, 38 retained a positive gap. Removing the Bronx plus January yielded −0.07 points. Removing the Bronx plus February yielded −0.24 points. Each removes 12 groups, leaving 28. These overlapping descriptive checks change the population and cannot be interpreted as independent trials.

In February alone, Bronx records without closure dates increased from 28 of 15,172 to 2,506 of 20,348. The additional 2,478 records account for 35.9% of the citywide net increase. Check follow-up time and administrative coding before interpreting this as a change in service.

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

## Repeat reporting

[How much could repeated requests change the conclusion?](DUPLICATES.md) The exploratory calculation identifies the break-even point and the data needed to test it.

## Next research test

Would borough comparisons change if we counted one reporting building per day instead of every request? Start with a small pilot, check building identifier coverage by borough and month, and compare request counts with building-day and building-week counts on the same eligible records. Report rank changes and excluded shares. A building-day can combine separate incidents or split a prolonged outage. Publish only aggregates.

For closure comparisons, separately measure the share with a valid closure recorded within 30 days of creation among requests with at least 30 days of follow-up. This requires timestamps beyond the current aggregates. Neither test is complete.

## Historical building concentration

**Source.** NYC Comptroller, [Turn Up the Heat](https://comptroller.nyc.gov/reports/turn-up-the-heat/), table “Complaints Received by Building in a Heat Season,” accessed December 20, 2026. The [20 published counts](building_counts.csv) are transposed into one row per season. Each entry counts buildings with complaints in that frequency range. The first range starts at one because the denominator excludes buildings with zero complaints.

**Exploratory calculation.** In 2021–22, 1,078 of 25,540 reporting buildings (4.22%) had more than 20 complaints each. Multiplying by the smallest possible count of 21 gives a floor of 22,638 complaints, approximately 16.76% of the published total of 135,041. The exact share is unknown. This illustrates why counting buildings may change the picture. It cannot establish how many outages occurred or explain missing dates in later seasons.

**Verification.** Run [check_buildings.py](check_buildings.py) with Python 3. It reconciles all four bins with [published annual building totals](historical.csv) and checks the implied minimum against complaint totals. The same building may recur across years. No individual records were added. AI assistance was used for transcription, coding and drafting. Independently verify against the source before manuscript submission.

## HPD workload context • FY2022–FY2026

**How much of the increase in emergency workload involved heat or hot water?** From FY2025 to FY2026, the count of unique emergency problems requiring HPD response rose by 45,429. Heat and hot water accounted for 26,786 of those additional problems (58.96%). This exploratory calculation describes the mix of problems, not staff hours.

| Fiscal year | Heat and hot water problems requiring response | Share of emergency problems requiring response | Median days to first inspection for heat and hot water |
|---|---:|---:|---:|
| 2022 | 131,603 | 43.77% | 2.1 |
| 2023 | 133,274 | 43.94% | 2.0 |
| 2024 | 144,134 | 41.10% | 1.6 |
| 2025 | 161,773 | 45.31% | 1.9 |
| 2026 | 188,559 | 46.85% | 2.0 |

**Source and units.** [NYC Mayor’s Management Report, FY2026, HPD](https://www.nyc.gov/assets/operations/downloads/pdf/mmr2026/hpd.pdf), Goal 1a performance indicators, actuals for emergency problems requiring response, emergency problems closed and median time to first inspection. Accessed December 21, 2026. [Transcribed snapshot](hpd_fy2026.csv) contains published fiscal-year aggregates. Heat includes hot water. No separate reuse license was identified in the table.

**Reproduce.** Run [check_hpd.py](check_hpd.py) with Python 3. Heat plus other emergency counts reconcile to each annual total for both measures. Annual shares divide heat problems requiring response by all emergency problems requiring response. The growth contribution divides changes in those same counts. Inspection medians are published values. AI assisted with transcription, code and drafting. Review against the report before academic use.

**Comparison limit.** Keep these fiscal years separate from October–May request cohorts. Annual closure totals do not identify which incoming problems closed. The figures cannot validate the 311 missing-date rate or measure repair time.
