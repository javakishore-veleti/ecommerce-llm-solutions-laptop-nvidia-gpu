-- V001: Create customer and customer_subscriptions tables (SQLite)

CREATE TABLE IF NOT EXISTS customer (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    customer_type TEXT NOT NULL CHECK (customer_type IN (
        'Individual', 'Business', 'Fleet', 'Partner', 'CompanyEmployee', 'PartnerEmployee'
    )),
    status TEXT NOT NULL DEFAULT 'Active',
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS customer_subscriptions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    subscription_id INTEGER NOT NULL,
    product_id INTEGER,
    status TEXT NOT NULL DEFAULT 'Active',
    effective_start_datetime TEXT NOT NULL DEFAULT (datetime('now')),
    effective_end_datetime TEXT,
    FOREIGN KEY (customer_id) REFERENCES customer(id)
);
