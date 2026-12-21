-- Align calendar months and boroughs, holding the earlier request mix fixed.
SELECT a.borough, substr(a.month,6,2) AS calendar_month,
       a.requests AS prior_n, b.requests AS recent_n,
       a.without_closed_date AS prior_missing,
       b.without_closed_date AS recent_missing,
       1.0 * a.requests * b.without_closed_date / b.requests AS expected_missing
FROM requests a JOIN requests b
  ON a.borough = b.borough AND date(a.month,'+1 year') = b.month
WHERE a.season = '2024-25' AND b.season = '2025-26'
  AND a.borough <> 'Unspecified'
ORDER BY a.month, a.borough;
