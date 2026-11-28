-- V002: Create subscription table (SQLite)

CREATE TABLE IF NOT EXISTS subscription (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subscription_name TEXT NOT NULL,
    subscription_code TEXT NOT NULL UNIQUE,
    customer_type TEXT NOT NULL CHECK (customer_type IN (
        'Individual', 'Business', 'Fleet', 'Partner', 'CompanyEmployee', 'PartnerEmployee'
    )),
    status TEXT NOT NULL DEFAULT 'Active',
    effective_start_datetime TEXT NOT NULL DEFAULT (datetime('now')),
    effective_end_datetime TEXT
);
