-- Roll up independently before joining. Duplicates cannot multiply another system's balance.
CREATE VIEW by_system AS
SELECT upper(trim(invoice_ref)) AS ref, system, count(*) AS n, sum(amount_pence) AS total,
       min(customer) AS customer, min(doc_date) AS doc_date
FROM records GROUP BY upper(trim(invoice_ref)), system;

CREATE VIEW comparison AS
WITH refs AS (SELECT DISTINCT ref FROM by_system)
SELECT k.ref, coalesce(b.n,0) AS billing_n, coalesce(c.n,0) AS crm_n, coalesce(e.n,0) AS erp_n,
       b.total AS billed_pence, c.total AS booked_pence, e.total AS posted_pence,
       coalesce(c.total,0)-coalesce(b.total,0) AS crm_minus_billing_pence,
       coalesce(e.total,0)-coalesce(b.total,0) AS erp_minus_billing_pence,
       trim(
         CASE WHEN b.n IS NULL THEN 'Missing billing|' ELSE '' END ||
         CASE WHEN c.n IS NULL THEN 'Missing CRM|' ELSE '' END ||
         CASE WHEN e.n IS NULL THEN 'Missing ERP|' ELSE '' END ||
         CASE WHEN max(coalesce(b.n,0),coalesce(c.n,0),coalesce(e.n,0))>1 THEN 'Duplicate reference|' ELSE '' END ||
         CASE WHEN b.n=1 AND ((c.n=1 AND c.total<>b.total) OR (e.n=1 AND e.total<>b.total)) THEN 'Amount mismatch|' ELSE '' END ||
         CASE WHEN b.customer='' OR c.customer='' OR e.customer='' THEN 'Missing customer ID|' ELSE '' END ||
         CASE WHEN b.n=1 AND b.customer<>'' AND ((c.n=1 AND c.customer<>'' AND c.customer<>b.customer) OR
                    (e.n=1 AND e.customer<>'' AND e.customer<>b.customer)) THEN 'Customer mismatch|' ELSE '' END ||
         CASE WHEN b.n=1 AND ((c.n=1 AND abs(julianday(c.doc_date)-julianday(b.doc_date))>2) OR
                    (e.n=1 AND abs(julianday(e.doc_date)-julianday(b.doc_date))>2)) THEN 'Timing difference|' ELSE '' END,'|') AS issues
FROM refs k
LEFT JOIN by_system b ON b.ref=k.ref AND b.system='billing'
LEFT JOIN by_system c ON c.ref=k.ref AND c.system='crm'
LEFT JOIN by_system e ON e.ref=k.ref AND e.system='erp';
