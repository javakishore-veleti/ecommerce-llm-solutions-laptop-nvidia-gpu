"""Create subscription table

Revision ID: v002
Revises: v001
"""
from alembic import op

revision = "v002"
down_revision = "v001"


def upgrade() -> None:
    op.execute("""
        CREATE TABLE IF NOT EXISTS subscription (
            id SERIAL PRIMARY KEY,
            subscription_name VARCHAR(255) NOT NULL,
            subscription_code VARCHAR(100) NOT NULL UNIQUE,
            customer_type VARCHAR(50) NOT NULL CHECK (customer_type IN (
                'Individual', 'Business', 'Fleet', 'Partner', 'CompanyEmployee', 'PartnerEmployee'
            )),
            status VARCHAR(50) NOT NULL DEFAULT 'Active',
            effective_start_datetime TIMESTAMP NOT NULL DEFAULT NOW(),
            effective_end_datetime TIMESTAMP
        )
    """)


def downgrade() -> None:
    op.execute("DROP TABLE IF EXISTS subscription")
