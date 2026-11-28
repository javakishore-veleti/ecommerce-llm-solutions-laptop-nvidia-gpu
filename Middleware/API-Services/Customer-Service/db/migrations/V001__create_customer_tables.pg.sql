-- V001: Create customer and customer_subscriptions tables (PostgreSQL)

CREATE TABLE IF NOT EXISTS customer (
    id SERIAL PRIMARY KEY,
    username VARCHAR(255) NOT NULL UNIQUE,
    first_name VARCHAR(255) NOT NULL,
    last_name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    customer_type VARCHAR(50) NOT NULL CHECK (customer_type IN (
        'Individual', 'Business', 'Fleet', 'Partner', 'CompanyEmployee', 'PartnerEmployee'
    )),
    status VARCHAR(50) NOT NULL DEFAULT 'Active',
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS customer_subscriptions (
    id SERIAL PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customer(id),
    subscription_id INTEGER NOT NULL,
    product_id INTEGER,
    status VARCHAR(50) NOT NULL DEFAULT 'Active',
    effective_start_datetime TIMESTAMP NOT NULL DEFAULT NOW(),
    effective_end_datetime TIMESTAMP
);
