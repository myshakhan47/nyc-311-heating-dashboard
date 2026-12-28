# Could repeat reporting erase the gap?

**Exploratory sensitivity analysis • December 28, 2026.** If each issue generates the same number of requests on average regardless of closure-date status, repeat reporting alone leaves the missing share unchanged. What matters is whether that balance changes between seasons.

## Why check this?

NYC’s [Rental Ripoff Recap, section 1.1](https://www.nyc.gov/assets/tenantprotection/downloads/pdf/rental-ripoffs-hearing-report-072026.pdf#page=37) describes a process in which several complaints in a building can share the primary complaint’s outcome. This account does not establish identical timestamps or confirm how each season was processed. Grouping related reports already appears in [prior work](../EVIDENCE.md). The calculation below makes no claim of novelty.

## What the snapshot can tell us

[NYC Open Data 311, erm2-nwe9](https://data.cityofnewyork.us/d/erm2-nwe9), [December 15 extract](../audit.json), HPD heat and hot water, October through May. These are derived results from the [existing monthly borough counts](../311_month_borough.csv), including unspecified boroughs. No additional requests were collected. Both sources reviewed December 28, 2026 via the city report and archived extract. No separate license was verified.

| Season | Missing date | Dated | Missing share |
|---|---:|---:|---:|
| 2024–25 | 4,241 | 276,186 | 1.5123% |
| 2025–26 | 11,149 | 330,675 | 3.2616% |

Assume each underlying issue generates requests that all share one date status. Define **r** as mean requests per missing-date issue divided by mean requests per dated issue. Dividing request odds (missing / dated) by r gives issue odds. Equal issue shares require equal issue odds, so the break-even ratio of later r to earlier r is (11,149 / 330,675) ÷ (4,241 / 276,186) = **2.1957**. This is a ratio of relative reporting frequencies, not an estimated duplicate rate.

For illustration only, set earlier r to 1. The earlier issue share then equals 1.5123%.

| Assumed later r | Implied later issue share |
|---:|---:|
| 1 | 3.2616% |
| 2 | 1.6578% |
| 2.1957 (rounded threshold) | 1.5123% |
| 3 | 1.1114% |

Run [python3 research/break_even.py](break_even.py) from the repository root. The script checks unique groups, count identities and both archived totals before computing the threshold with exact fractions. Scenarios are hypothetical and use unadjusted counts. They do not resolve unequal follow-up.

**Next check.** Seek verified primary-to-duplicate links and report the fraction of linked groups containing both statuses. Mixed groups violate the model assumption. A shared building and date alone cannot establish linkage. Keep individual records private.

AI assisted with source review, algebra, code and drafting. Author review should verify the operational definition and prior-study overlap before reuse.
