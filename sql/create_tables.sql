-- Renewable Energy Markets Analytics Demo
-- Purpose:
-- This file defines the intended relational schema for tracking
-- feedstock intake, facility production, environmental credits,
-- market prices, contracts, revenue reconciliation, and audit documents.
--
-- The project uses synthetic CSV files loaded into SQLite through Python.
-- This schema documents how the tables are structured and how the business workflow connects.

DROP TABLE IF EXISTS facilities;
DROP TABLE IF EXISTS generators;
DROP TABLE IF EXISTS feedstock_loads;
DROP TABLE IF EXISTS production;
DROP TABLE IF EXISTS environmental_credits;
DROP TABLE IF EXISTS market_prices;
DROP TABLE IF EXISTS offtake_contracts;
DROP TABLE IF EXISTS revenue_reconciliation;
DROP TABLE IF EXISTS audit_documents;

CREATE TABLE facilities (
    facility_id TEXT PRIMARY KEY,
    facility_name TEXT,
    state TEXT,
    facility_type TEXT,
    feedstock_type TEXT,
    monthly_capacity_tons REAL,
    accepts_packaged_food BOOLEAN
);

CREATE TABLE generators (
    generator_id TEXT PRIMARY KEY,
    generator_type TEXT,
    city TEXT,
    state TEXT,
    estimated_food_waste_tons_per_week REAL,
    subject_to_ma_organics_ban BOOLEAN
);

CREATE TABLE feedstock_loads (
    month TEXT,
    generator_id TEXT,
    facility_id TEXT,
    gross_tons REAL,
    contamination_rate REAL,
    accepted_tons REAL,
    rejected_tons REAL,
    requires_depackaging BOOLEAN
);

CREATE TABLE production (
    month TEXT,
    facility_id TEXT,
    accepted_tons REAL,
    biogas_mmbtu REAL,
    rng_mmbtu REAL,
    electricity_mwh REAL,
    downtime_hours REAL,
    data_quality_flag TEXT
);

CREATE TABLE environmental_credits (
    month TEXT,
    facility_id TEXT,
    credit_type TEXT,
    vintage TEXT,
    quantity_generated REAL,
    quantity_verified REAL,
    quantity_sold REAL,
    status TEXT
);

CREATE TABLE market_prices (
    month TEXT,
    credit_type TEXT,
    avg_market_price REAL,
    low_price REAL,
    high_price REAL
);

CREATE TABLE offtake_contracts (
    contract_id TEXT PRIMARY KEY,
    facility_id TEXT,
    counterparty TEXT,
    product_type TEXT,
    pricing_type TEXT,
    start_date TEXT,
    end_date TEXT,
    contracted_volume REAL,
    amendment_status TEXT
);

CREATE TABLE revenue_reconciliation (
    month TEXT,
    facility_id TEXT,
    energy_revenue REAL,
    credit_revenue REAL,
    expected_revenue REAL,
    booked_revenue REAL,
    variance REAL,
    reconciliation_status TEXT
);

CREATE TABLE audit_documents (
    month TEXT,
    facility_id TEXT,
    document_type TEXT,
    status TEXT
);