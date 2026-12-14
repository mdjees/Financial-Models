WITH daily AS (SELECT symbol,day,COUNT(*) AS n,MIN(price) AS price FROM quotes GROUP BY symbol,day),
history AS (SELECT *, LAG(CASE WHEN n=1 AND typeof(price) IN ('real','integer') AND price>0 THEN price END) OVER(PARTITION BY symbol ORDER BY day) AS prior
 FROM daily WHERE day<='2025-04-30')
SELECT u.symbol,h.day,h.price,h.prior,CASE WHEN h.day IS NULL THEN 'Missing today'
 WHEN h.n>1 THEN 'Duplicate quote' WHEN typeof(h.price) NOT IN ('real','integer') OR h.price<=0 THEN 'Invalid price'
 WHEN h.prior IS NULL THEN 'No comparable history'
 WHEN ABS(h.price/h.prior-1)>0.20 THEN 'Move over 20%' ELSE 'Pass' END AS decision
 FROM universe u LEFT JOIN history h ON u.symbol=h.symbol AND h.day='2025-04-30' ORDER BY u.symbol
