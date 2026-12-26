SELECT category,
       COUNT(*) AS tickets,
       ROUND(100.0 * AVG(CASE WHEN sla_breached IN (1, 'True') THEN 1 ELSE 0 END), 1) AS breach_pct,
       ROUND(AVG(csat), 2) AS avg_csat
FROM tickets
GROUP BY category
ORDER BY breach_pct DESC;

SELECT category,
       COUNT(*) AS tickets,
       ROUND(100.0 * AVG(CASE WHEN kb_article_missing IN (1, 'True') THEN 1 ELSE 0 END), 1) AS kb_missing_pct
FROM tickets
GROUP BY category
ORDER BY kb_missing_pct DESC;

SELECT strftime('%Y-%m', created_at) AS month,
       COUNT(*) AS tickets,
       ROUND(100.0 * AVG(CASE WHEN sla_breached IN (1, 'True') THEN 1 ELSE 0 END), 1) AS breach_pct,
       ROUND(AVG(csat), 2) AS avg_csat
FROM tickets
GROUP BY month
ORDER BY month;

SELECT sla_breached,
       COUNT(*) AS tickets,
       ROUND(AVG(csat), 2) AS avg_csat,
       ROUND(100.0 * AVG(CASE WHEN reopened IN (1, 'True') THEN 1 ELSE 0 END), 1) AS reopened_pct
FROM tickets
GROUP BY sla_breached;
