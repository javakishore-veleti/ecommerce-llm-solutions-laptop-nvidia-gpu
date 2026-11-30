"""Add ingest_progress_json to app_end_point_def and unique key on sizes

Revision ID: v009
Revises: v008
"""
from alembic import op

revision = "v009"
down_revision = "v008"


def upgrade() -> None:
    # Add JSONB column for tracking dataset ingest progress
    op.execute("""
        ALTER TABLE app_end_point_def
        ADD COLUMN IF NOT EXISTS ingest_progress_json JSONB
    """)

    # Truncate sizes table (old blind-INSERT data) before adding unique constraint
    op.execute("TRUNCATE TABLE nike_products_66k.sizes")

    # Add composite unique constraint for UPSERT support
    op.execute("""
        ALTER TABLE nike_products_66k.sizes
        ADD CONSTRAINT uq_sizes_gtin_country UNIQUE (gtin, country_code)
    """)


def downgrade() -> None:
    op.execute("ALTER TABLE nike_products_66k.sizes DROP CONSTRAINT IF EXISTS uq_sizes_gtin_country")
    op.execute("ALTER TABLE app_end_point_def DROP COLUMN IF EXISTS ingest_progress_json")
