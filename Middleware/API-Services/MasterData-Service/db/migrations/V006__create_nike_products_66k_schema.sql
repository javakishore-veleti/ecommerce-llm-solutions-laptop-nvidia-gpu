-- V006: Create nike_products_66k schema tables (SQLite — no schema support, uses prefix)

-- Nike raw product-size-country rows from the 66K CSV
CREATE TABLE IF NOT EXISTS nike_products_66k_sizes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    style_color TEXT,
    product_name TEXT,
    country_code TEXT,
    country_name TEXT,
    gtin TEXT,
    nike_size TEXT,
    stock_level TEXT,
    price REAL,
    currency TEXT,
    url TEXT,
    scraped_at TEXT,
    inserted_at TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_np66k_sizes_style_color ON nike_products_66k_sizes(style_color);
CREATE INDEX IF NOT EXISTS idx_np66k_sizes_country_code ON nike_products_66k_sizes(country_code);
CREATE INDEX IF NOT EXISTS idx_np66k_sizes_gtin ON nike_products_66k_sizes(gtin);

-- Nike distinct products (deduplicated from sizes)
CREATE TABLE IF NOT EXISTS nike_products_66k_products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    style_color TEXT UNIQUE,
    product_name TEXT,
    category TEXT,
    sub_category TEXT,
    description TEXT,
    countries_available INTEGER DEFAULT 0,
    min_price REAL,
    max_price REAL,
    created_at TEXT DEFAULT (datetime('now')),
    updated_at TEXT DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_np66k_products_style ON nike_products_66k_products(style_color);
