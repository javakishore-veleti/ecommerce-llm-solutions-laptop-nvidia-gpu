"""Create product_variant, product_variant_metadata, product_rate_plan, product_subscription_type tables

Revision ID: v017
Revises: v016
"""
from alembic import op

revision = "v017"
down_revision = "v016"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # product_variant — a specific sellable version of a product (e.g., a shoe size, a subscription tier)
    op.execute("""
        CREATE TABLE IF NOT EXISTS product_variant (
            id SERIAL PRIMARY KEY,
            product_id INTEGER NOT NULL REFERENCES product(id),
            status VARCHAR(50) NOT NULL DEFAULT 'Active',
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        )
    """)
    op.execute("CREATE INDEX IF NOT EXISTS idx_product_variant_product_id ON product_variant(product_id)")

    # product_variant_metadata — country-specific variant details (sku, size, color, etc.)
    op.execute("""
        CREATE TABLE IF NOT EXISTS product_variant_metadata (
            id SERIAL PRIMARY KEY,
            variant_id INTEGER NOT NULL REFERENCES product_variant(id),
            sku VARCHAR(50) NOT NULL,
            country_code VARCHAR(10) NOT NULL,
            size VARCHAR(50),
            color VARCHAR(100),
            additional_metadata_json JSONB,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
            UNIQUE(sku, country_code)
        )
    """)
    op.execute("CREATE INDEX IF NOT EXISTS idx_pvm_variant_id ON product_variant_metadata(variant_id)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_pvm_sku ON product_variant_metadata(sku)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_pvm_country_code ON product_variant_metadata(country_code)")

    # product_rate_plan — pricing per variant, scoped to countries
    op.execute("""
        CREATE TABLE IF NOT EXISTS product_rate_plan (
            id SERIAL PRIMARY KEY,
            product_id INTEGER NOT NULL REFERENCES product(id),
            variant_id INTEGER REFERENCES product_variant(id),
            currency VARCHAR(10) NOT NULL,
            price NUMERIC(10,2) NOT NULL,
            all_countries BOOLEAN,
            countries_json JSONB,
            additional_metadata_json JSONB,
            status VARCHAR(50) NOT NULL DEFAULT 'Active',
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        )
    """)
    op.execute("CREATE INDEX IF NOT EXISTS idx_prp_product_id ON product_rate_plan(product_id)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_prp_variant_id ON product_rate_plan(variant_id)")

    # product_subscription_type — assigns a subscription type to a variant
    op.execute("""
        CREATE TABLE IF NOT EXISTS product_subscription_type (
            id SERIAL PRIMARY KEY,
            variant_id INTEGER NOT NULL REFERENCES product_variant(id),
            subscription_type VARCHAR(50) NOT NULL,
            additional_metadata_json JSONB,
            status VARCHAR(50) NOT NULL DEFAULT 'Active',
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        )
    """)
    op.execute("CREATE INDEX IF NOT EXISTS idx_pst_variant_id ON product_subscription_type(variant_id)")


def downgrade() -> None:
    op.execute("DROP TABLE IF EXISTS product_subscription_type")
    op.execute("DROP TABLE IF EXISTS product_rate_plan")
    op.execute("DROP TABLE IF EXISTS product_variant_metadata")
    op.execute("DROP TABLE IF EXISTS product_variant")
