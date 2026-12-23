[**Explore the published Tableau Public dashboard**](https://public.tableau.com/app/profile/mysha.fahmida.khan/viz/NYC311HeatingServiceRequestClosureAnalysis/NYC311HeatingServiceRequests) · Native Tableau visualization of request volume and missing closure-date share.

[Mysha Fahmida Khan · Analytics portfolio](https://github.com/myshakhan47/workforce-retention-analysis/blob/main/PORTFOLIO.md)

# NYC 311 | Heat & Hot Water

**Can citywide response-time reports be compared fairly?** Across 622,251 requests, the share missing a closure date more than doubled. Holding borough and month weights constant barely changed the result. A reporting team should check which requests drop out before comparing response times.

[Read the research brief](research/) · [Inspect the SQL](research/matched.sql) · [Download the interactive dashboard](https://github.com/myshakhan47/nyc-311-heating-dashboard/raw/refs/heads/main/dashboard.html)

[![Missing closure dates rose from 1.51% to 3.26%, or 3.22% after adjustment](research/comparison.svg)](research/)

![Two-season comparison of request volumes and records without a closure date.](dashboard-preview.png)

| Heating season | Requests | With closure date | Without closure date | Missing share |
|---|---:|---:|---:|---:|
| Oct 2024–May 2025 | 280,427 | 276,186 | 4,241 | 1.51% |
| Oct 2025–May 2026 | 341,824 | 330,675 | 11,149 | 3.26% |
| **Total** | **622,251** | **606,861** | **15,390** | **2.47%** |

## What the data tells us
- NYC recorded more requests in the second season, and the missing-date share was higher. Before comparing response speed across seasons or boroughs, check which records are missing dates and why.
- **One request is not one outage. One closure date is not one repair.** A missing date is not equivalent to “still open.” This dashboard does not measure heat restoration, inspection speed, or differences in service quality.
- For the research paper, the next step is to validate the linkage to HPD's public problem records and test whether counting a likely incident instead of every request changes the comparison. A prior study already grouped related complaints, so the publication question is whether the *benchmark itself* changes.

## Open or rebuild it
- Download [dashboard.html](dashboard.html) and open it in a browser for season and borough filters. GitHub renders the chart above, not the HTML app.
- Import [the aggregate CSV](311_month_borough.csv) into either BI tool using [the Tableau and Power BI guide](TABLEAU-POWERBI.md).
- [The evidence notes](EVIDENCE.md) distinguish official sources, validation, and research uncertainty.
- To reproduce: run `python fetch_aggregates.py` (public API), then `python build_dashboard.py` (requires Pillow) to regenerate the offline dashboard and image. [Audit record](audit.json) gives the extract time and independent totals.

## Scope
Public [NYC Open Data 311](https://data.nyc.gov/d/erm2-nwe9) records filtered to HPD, Problem = Heat/Hot Water, October–May for two consecutive seasons. Created month and borough are the only dimensions. Nonstandard boroughs roll into Unspecified. The API returns aggregate counts rather than addresses or individual records. Data can be revised after extraction.


## Try it in three clicks

After downloading and opening [dashboard.html](dashboard.html) in your browser:

1. **Season:** pick **Both seasons** to line up October through May in both years.
2. **Borough:** switch from **All boroughs** to **Bronx**, then **Brooklyn**, and compare the shapes.
3. **Measure:** choose **Missing closure date (%)** to compare documentation coverage instead of complaint volume. Look at counts as well as percentages, especially for small groups.

## How the KPIs work

| KPI | Calculation | What it does not mean |
| --- | --- | --- |
| Requests | Count of 311 records created in the selected period | Unique buildings, households, or outages |
| With a closure date | Count of records with a populated administrative closure date | Verified repair or restored heat |
| Without a closure date | Requests minus records with a closure date | Requests confirmed to still be open |
| Missing closure-date share | Sum of missing dates divided by sum of requests in the selection | A simple average of borough rates or a service-quality score |

**Data check:** The 82 aggregate rows reconcile to 622,251 requests. In both seasons, requests with a date plus requests without a date equal total requests. See the [audit record](audit.json) for the independently queried totals and snapshot date.

**Decision this supports:** Identify where and when records deserve a closer audit before using them for a response-time KPI. A next step is to validate a sample against inspection or other public HPD records, not to rank boroughs by repair performance.

## Where to start the audit

Citywide, the number of records missing closure dates rose by 6,908. The Bronx accounts for 4,969 of that net change (71.9%). Brooklyn saw more requests but fewer missing dates. Growth in request volume alone does not explain the pattern.

| Borough | Missing share 2024–25 | Missing share 2025–26 | Change in missing count |
|---|---:|---:|---:|
| Bronx | 1.08% | 5.16% | +4,969 |
| Manhattan | 1.31% | 3.43% | +1,952 |
| Queens | 1.47% | 1.80% | +263 |
| Brooklyn | 2.28% | 1.52% | −215 |
| Staten Island | 2.92% | 0.82% | −61 |
| Unspecified | 0% | 0% | 0 |

Start with the Bronx and Manhattan. Compare records at the same age after creation to check whether the newer season had less time to accumulate closures. The current snapshot cannot resolve that question. Run [audit_by_borough.py](audit_by_borough.py) with Python 3 to verify counts and weighted percentages offline.
