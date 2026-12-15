# Evidence notes | NYC 311 Heat & Hot Water

| Evidence | Supports | Does not support |
|---|---|---|
| [NYC Open Data 311](https://data.nyc.gov/d/erm2-nwe9), [audit](audit.json) | Number of matching service-request records and whether the closure-date field is populated. Grouped counts reconciled to independent season totals. | The number of unique outages, residents affected, or confirmed repairs. |
| [NYC Comptroller, Turn Up the Heat](https://comptroller.nyc.gov/reports/turn-up-the-heat/) | Reports can be linked and close together; administrative closure can follow an inspection or inability to gain access. | A confirmation about what happened in every row. |
| [NYC HPD public problems data](https://data.cityofnewyork.us/d/ygpa-z7cr) | Metadata identifies a matching 311 key. An earlier two-day spot check matched 199/200 IDs, not a coverage estimate. | Valid inspection timestamps, match quality for the entire dataset, or proof of restoration. |
| [Leo and Pate, Complainer’s Dilemma](https://onlinelibrary.wiley.com/doi/full/10.1111/jpet.70011) | Related research has already grouped complaints into issue proxies; grouping them is not itself a novel contribution. | Validation of a new cross-season comparison. |

**Quality checks run:** Event windows cover eight months each, borough-level totals reconcile, every count is nonnegative, and records with and without closure dates sum to all requests in each aggregate row. Source API retrieves only monthly/borough totals. No interviews were used.

**What a stronger manuscript would need:** a stratified linkage audit, independently validated outcome labels, a frozen comparison plan before inspecting subgroup speed results, and sensitivity checks for missing data and repeat complaints. Treat the dashboard as a transparent descriptive artifact, not a manuscript result about repairs.
