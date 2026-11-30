"""Rename nike_size column to product_size in sizes table

Revision ID: v010
Revises: v009
"""
from alembic import op

revision = "v010"
down_revision = "v009"


def upgrade() -> None:
    op.execute("""
        ALTER TABLE nike_products_66k.sizes
        RENAME COLUMN nike_size TO product_size
    """)


def downgrade() -> None:
    op.execute("""
        ALTER TABLE nike_products_66k.sizes
        RENAME COLUMN product_size TO nike_size
    """)
