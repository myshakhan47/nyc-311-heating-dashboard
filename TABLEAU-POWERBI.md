# Build the dashboard in Tableau or Power BI

**Recommended for this portfolio:** start with Tableau and finish one report before recreating the same visuals in Power BI. You don't need account access to inspect the CSV or browse the GitHub charts.

## Tableau
1. Connect to `311_month_borough.csv` as a text file. Set **month** to Date, **season** and **borough** to Dimensions, and the three counts to numeric Measures.
2. Create a calculated field **Missing closure date share** = `SUM([without_closed_date]) / SUM([requests])`. Format as a percentage. Never average precomputed borough percentages.
3. Create two worksheets: **Monthly volume** (month on Columns, SUM(requests) on Rows), and **Closure date coverage** (season on Rows; show SUM(requests), SUM(with_closed_date), SUM(without_closed_date) and the share). Add season and borough filters and apply them to both worksheets.
4. Assemble a dashboard with three KPI cards, the monthly chart, the coverage table, and the warning from the README. Verify no-filter totals: **622,251 requests, 606,861 dated, 15,390 without a date**. Then filter to 2025–26 and check **341,824 requests**.
5. Save locally. Add a screenshot or workbook to a private GitHub repo if you want version history. Tableau Public makes the visualization public; do not publish it without deciding what you want to share.

## Power BI Desktop
1. Get data → Text/CSV. Import the same file as `Requests` and set month to Date, counts to Whole Number.
2. Create these measures:
   - `Requests logged = SUM('Requests'[requests])`
   - `With closure date = SUM('Requests'[with_closed_date])`
   - `Without closure date = SUM('Requests'[without_closed_date])`
   - `Missing closure date share = DIVIDE([Without closure date], [Requests logged])`
3. Use cards, a month series and a season-level table plus season/borough slicers. Run the same QA totals. Save a PBIX or supported Power BI Project (PBIP) if using source control. “Publish to web” is public and not a private-sharing control.

No Tableau or Power BI workbook is included or claimed. The delivered `dashboard.html` is already interactive when opened locally in a browser; GitHub's repository page shows the static preview.
