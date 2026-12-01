"""Fix dataset seed: status=pending, total_rows=0 until pipelines run

Revision ID: v012
Revises: v011
"""
from alembic import op

revision = "v012"
down_revision = "v011"


def upgrade() -> None:
    op.execute("""
        UPDATE dataset
        SET status = 'pending',
            total_rows = 0,
            updated_at = NOW()
        WHERE name = 'nike_products_66k'
          AND status = 'active'
    """)


def downgrade() -> None:
    op.execute("""
        UPDATE dataset
        SET status = 'active',
            total_rows = 66431,
            updated_at = NOW()
        WHERE name = 'nike_products_66k'
    """)
