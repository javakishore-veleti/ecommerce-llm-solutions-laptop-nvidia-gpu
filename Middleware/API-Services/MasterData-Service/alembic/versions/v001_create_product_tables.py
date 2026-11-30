"""Create product, product_bundles, and country_products tables

Revision ID: v001
Revises: None
"""
from alembic import op

revision = "v001"
down_revision = None


def upgrade() -> None:
    op.execute("""
        CREATE TABLE IF NOT EXISTS product (
            id SERIAL PRIMARY KEY,
            product_name VARCHAR(255) NOT NULL,
            product_code VARCHAR(100) NOT NULL UNIQUE,
            product_level VARCHAR(20) NOT NULL CHECK (product_level IN ('Single', 'Bundled')),
            status VARCHAR(50) NOT NULL DEFAULT 'Active',
            effective_start_datetime TIMESTAMP NOT NULL DEFAULT NOW(),
            effective_end_datetime TIMESTAMP
        )
    """)
    op.execute("""
        CREATE TABLE IF NOT EXISTS product_bundles (
            id SERIAL PRIMARY KEY,
            product_id INTEGER NOT NULL REFERENCES product(id),
            contains_product_id INTEGER NOT NULL REFERENCES product(id),
            status VARCHAR(50) NOT NULL DEFAULT 'Active',
            effective_start_datetime TIMESTAMP NOT NULL DEFAULT NOW(),
            effective_end_datetime TIMESTAMP
        )
    """)
    op.execute("""
        CREATE TABLE IF NOT EXISTS country_products (
            id SERIAL PRIMARY KEY,
            country_code VARCHAR(10) NOT NULL,
            product_id INTEGER NOT NULL REFERENCES product(id),
            status VARCHAR(50) NOT NULL DEFAULT 'Active',
            effective_start_datetime TIMESTAMP NOT NULL DEFAULT NOW(),
            effective_end_datetime TIMESTAMP,
            UNIQUE(country_code, product_id)
        )
    """)


def downgrade() -> None:
    op.execute("DROP TABLE IF EXISTS country_products")
    op.execute("DROP TABLE IF EXISTS product_bundles")
    op.execute("DROP TABLE IF EXISTS product")
