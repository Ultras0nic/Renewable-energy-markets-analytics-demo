-- 1. Monthly RNG production by facility
SELECT 
    p.month,
    f.facility_name,
    p.rng_mmbtu,
    p.electricity_mwh,
    p.downtime_hours,
    p.data_quality_flag
FROM production p
JOIN facilities f
    ON p.facility_id = f.facility_id
ORDER BY p.month, p.rng_mmbtu DESC;


-- 2. Feedstock accepted vs rejected by facility
SELECT
    fl.month,
    f.facility_name,
    ROUND(SUM(fl.gross_tons), 2) AS gross_tons,
    ROUND(SUM(fl.accepted_tons), 2) AS accepted_tons,
    ROUND(SUM(fl.rejected_tons), 2) AS rejected_tons,
    ROUND(SUM(fl.rejected_tons) / SUM(fl.gross_tons), 3) AS rejection_rate
FROM feedstock_loads fl
JOIN facilities f
    ON fl.facility_id = f.facility_id
GROUP BY fl.month, f.facility_name
ORDER BY fl.month, rejection_rate DESC;


-- 3. Environmental credits generated, verified, and sold
SELECT
    month,
    credit_type,
    ROUND(SUM(quantity_generated), 2) AS total_generated,
    ROUND(SUM(quantity_verified), 2) AS total_verified,
    ROUND(SUM(quantity_sold), 2) AS total_sold
FROM environmental_credits
GROUP BY month, credit_type
ORDER BY month, credit_type;


-- 4. Credits pending verification
SELECT
    month,
    facility_id,
    credit_type,
    vintage,
    quantity_generated,
    quantity_verified,
    status
FROM environmental_credits
WHERE status = 'Pending'
ORDER BY month, credit_type;


-- 5. Expected revenue vs booked revenue
SELECT
    r.month,
    f.facility_name,
    r.energy_revenue,
    r.credit_revenue,
    r.expected_revenue,
    r.booked_revenue,
    r.variance,
    r.reconciliation_status
FROM revenue_reconciliation r
JOIN facilities f
    ON r.facility_id = f.facility_id
ORDER BY ABS(r.variance) DESC;


-- 6. Facilities needing reconciliation review
SELECT
    r.month,
    f.facility_name,
    r.expected_revenue,
    r.booked_revenue,
    r.variance
FROM revenue_reconciliation r
JOIN facilities f
    ON r.facility_id = f.facility_id
WHERE r.reconciliation_status = 'Review'
ORDER BY ABS(r.variance) DESC;


-- 7. Contracts with pending amendments or near-term expiration
SELECT
    contract_id,
    facility_id,
    counterparty,
    product_type,
    pricing_type,
    end_date,
    amendment_status
FROM offtake_contracts
WHERE amendment_status IN ('Pending', 'Review')
   OR end_date <= '2025-12-31'
ORDER BY end_date;


-- 8. Market price trend by credit type
SELECT
    month,
    credit_type,
    avg_market_price,
    low_price,
    high_price
FROM market_prices
ORDER BY credit_type, month;


-- 9. Missing or late audit documents
SELECT
    month,
    facility_id,
    document_type,
    status
FROM audit_documents
WHERE status IN ('Missing', 'Late', 'Pending')
ORDER BY month, facility_id, document_type;


-- 10. MA generators subject to commercial organics waste ban
SELECT
    generator_id,
    generator_type,
    city,
    estimated_food_waste_tons_per_week,
    subject_to_ma_organics_ban
FROM generators
WHERE subject_to_ma_organics_ban = 1
ORDER BY estimated_food_waste_tons_per_week DESC;