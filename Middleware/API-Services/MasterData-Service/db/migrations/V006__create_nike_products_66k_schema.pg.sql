-- V006: Create nike_products_66k schema and tables (PostgreSQL)

CREATE SCHEMA IF NOT EXISTS nike_products_66k;

-- Nike raw product-size-country rows from the 66K CSV
CREATE TABLE IF NOT EXISTS nike_products_66k.sizes (
    id SERIAL PRIMARY KEY,
    style_color VARCHAR(50),
    product_name TEXT,
    country_code VARCHAR(10),
    country_name VARCHAR(100),
    gtin VARCHAR(20),
    nike_size VARCHAR(20),
    stock_level VARCHAR(20),
    price NUMERIC(10, 2),
    currency VARCHAR(10),
    url TEXT,
    scraped_at TIMESTAMP,
    inserted_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_np66k_sizes_style_color ON nike_products_66k.sizes(style_color);
CREATE INDEX IF NOT EXISTS idx_np66k_sizes_country_code ON nike_products_66k.sizes(country_code);
CREATE INDEX IF NOT EXISTS idx_np66k_sizes_gtin ON nike_products_66k.sizes(gtin);

-- Nike distinct products (deduplicated from sizes)
CREATE TABLE IF NOT EXISTS nike_products_66k.products (
    id SERIAL PRIMARY KEY,
    style_color VARCHAR(50) UNIQUE,
    product_name TEXT,
    category VARCHAR(100),
    sub_category VARCHAR(100),
    description TEXT,
    countries_available INTEGER DEFAULT 0,
    min_price NUMERIC(10, 2),
    max_price NUMERIC(10, 2),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_np66k_products_style ON nike_products_66k.products(style_color);

-- PgVector embeddings within the same schema
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS nike_products_66k.product_embeddings (
    id SERIAL PRIMARY KEY,
    style_color VARCHAR(50),
    country_code VARCHAR(10),
    product_name TEXT,
    document_text TEXT,
    embedding vector(768),
    metadata JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_np66k_emb_style ON nike_products_66k.product_embeddings(style_color);
CREATE INDEX IF NOT EXISTS idx_np66k_emb_country ON nike_products_66k.product_embeddings(country_code);
