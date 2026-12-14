WITH refs AS (SELECT invoice FROM invoices UNION SELECT invoice FROM payments),
received AS (SELECT invoice,SUM(amount) AS paid FROM payments GROUP BY invoice)
SELECT invoice, i.amount AS billed,COALESCE(paid,0) AS receipts,COALESCE(i.amount,0)-COALESCE(paid,0) AS balance,
 CASE WHEN i.amount IS NULL THEN 'Unallocated' WHEN paid IS NULL THEN 'Unpaid'
 WHEN paid=i.amount THEN 'Matched' WHEN paid<i.amount THEN 'Partial' ELSE 'Overpayment' END AS status
FROM refs LEFT JOIN invoices i USING(invoice) LEFT JOIN received USING(invoice) ORDER BY invoice
