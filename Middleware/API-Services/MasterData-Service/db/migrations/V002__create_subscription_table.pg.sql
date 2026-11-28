-- V002: Create subscription table (PostgreSQL)

CREATE TABLE IF NOT EXISTS subscription (
    id SERIAL PRIMARY KEY,
    subscription_name VARCHAR(255) NOT NULL,
    subscription_code VARCHAR(100) NOT NULL UNIQUE,
    customer_type VARCHAR(50) NOT NULL CHECK (customer_type IN (
        'Individual', 'Business', 'Fleet', 'Partner', 'CompanyEmployee', 'PartnerEmployee'
    )),
    status VARCHAR(50) NOT NULL DEFAULT 'Active',
    effective_start_datetime TIMESTAMP NOT NULL DEFAULT NOW(),
    effective_end_datetime TIMESTAMP
);
