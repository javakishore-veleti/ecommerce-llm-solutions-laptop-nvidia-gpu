-- V001: Create product, product_bundles, and country_products tables (SQLite)

CREATE TABLE IF NOT EXISTS product (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    product_code TEXT NOT NULL UNIQUE,
    product_level TEXT NOT NULL CHECK (product_level IN ('Single', 'Bundled')),
    status TEXT NOT NULL DEFAULT 'Active',
    effective_start_datetime TEXT NOT NULL DEFAULT (datetime('now')),
    effective_end_datetime TEXT
);

CREATE TABLE IF NOT EXISTS product_bundles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    contains_product_id INTEGER NOT NULL,
    status TEXT NOT NULL DEFAULT 'Active',
    effective_start_datetime TEXT NOT NULL DEFAULT (datetime('now')),
    effective_end_datetime TEXT,
    FOREIGN KEY (product_id) REFERENCES product(id),
    FOREIGN KEY (contains_product_id) REFERENCES product(id)
);

CREATE TABLE IF NOT EXISTS country_products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    country_code TEXT NOT NULL,
    product_id INTEGER NOT NULL,
    status TEXT NOT NULL DEFAULT 'Active',
    effective_start_datetime TEXT NOT NULL DEFAULT (datetime('now')),
    effective_end_datetime TEXT,
    FOREIGN KEY (product_id) REFERENCES product(id),
    UNIQUE(country_code, product_id)
);
