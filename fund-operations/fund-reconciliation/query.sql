WITH keys AS (SELECT ref FROM orders UNION SELECT ref FROM confirmations),
o AS (SELECT ref,COUNT(*) AS n,MIN(nav) AS nav,
 MAX(CASE WHEN kind IS NULL OR kind NOT IN ('Buy','Redeem') OR typeof(amount) NOT IN ('real','integer') OR amount<=0 THEN 1 ELSE 0 END) AS bad_order,
 SUM(CASE WHEN kind='Redeem' THEN -amount ELSE amount END) AS signed FROM orders GROUP BY ref),
c AS (SELECT ref,COUNT(*) AS n,MAX(CASE WHEN typeof(cash) NOT IN ('real','integer') OR typeof(units) NOT IN ('real','integer') THEN 1 ELSE 0 END) AS bad_confirmation,SUM(cash) AS cash,SUM(units) AS units FROM confirmations GROUP BY ref)
SELECT k.ref,signed AS expected_cash,cash,signed/nav AS expected_units,units,
 CASE WHEN TRIM(COALESCE(k.ref,''))='' THEN 'Invalid reference' WHEN o.n>1 OR c.n>1 THEN 'Duplicate reference' WHEN bad_order=1 THEN 'Invalid order' WHEN o.n IS NOT NULL AND (typeof(nav) NOT IN ('real','integer') OR nav<=0) THEN 'Invalid NAV' WHEN bad_confirmation=1 THEN 'Invalid confirmation' WHEN o.n IS NULL THEN 'Unbooked confirmation' WHEN c.n IS NULL THEN 'Unconfirmed'

 WHEN ABS(cash-signed)>0.01 THEN 'Cash break' WHEN ABS(units-signed/nav)>0.001 THEN 'Unit break'
 ELSE 'Matched' END AS status FROM keys k LEFT JOIN o USING(ref) LEFT JOIN c USING(ref) ORDER BY k.ref
