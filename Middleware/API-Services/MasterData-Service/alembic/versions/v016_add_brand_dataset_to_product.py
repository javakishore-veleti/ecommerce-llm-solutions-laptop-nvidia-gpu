"""Add brand and dataset_name columns to product table

Revision ID: v016
Revises: v015
"""
from alembic import op

revision = "v016"
down_revision = "v015"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("ALTER TABLE product ADD COLUMN IF NOT EXISTS brand VARCHAR(100)")
    op.execute("ALTER TABLE product ADD COLUMN IF NOT EXISTS dataset_name VARCHAR(100)")
    op.execute("ALTER TABLE product ADD COLUMN IF NOT EXISTS created_at TIMESTAMP DEFAULT NOW()")
    op.execute("ALTER TABLE product ADD COLUMN IF NOT EXISTS updated_at TIMESTAMP DEFAULT NOW()")


def downgrade() -> None:
    op.execute("ALTER TABLE product DROP COLUMN IF EXISTS updated_at")
    op.execute("ALTER TABLE product DROP COLUMN IF EXISTS created_at")
    op.execute("ALTER TABLE product DROP COLUMN IF EXISTS dataset_name")
    op.execute("ALTER TABLE product DROP COLUMN IF EXISTS brand")
