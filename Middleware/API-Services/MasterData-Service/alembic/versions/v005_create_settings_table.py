"""Create settings table

Revision ID: v005
Revises: v004
"""
from alembic import op

revision = "v005"
down_revision = "v004"


def upgrade() -> None:
    op.execute("""
        CREATE TABLE IF NOT EXISTS settings (
            id SERIAL PRIMARY KEY,
            purpose VARCHAR(255) NOT NULL,
            source VARCHAR(255),
            target VARCHAR(255),
            optional_fields JSONB,
            status VARCHAR(50) NOT NULL DEFAULT 'pending',
            latest_status VARCHAR(50),
            latest_status_dt TIMESTAMP,
            first_status_dt TIMESTAMP NOT NULL DEFAULT NOW(),
            created_on TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_on TIMESTAMP NOT NULL DEFAULT NOW(),
            created_by VARCHAR(100),
            updated_by VARCHAR(100)
        )
    """)
    op.execute("CREATE INDEX IF NOT EXISTS idx_settings_purpose ON settings(purpose)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_settings_status ON settings(status)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_settings_created_on ON settings(created_on)")


def downgrade() -> None:
    op.execute("DROP TABLE IF EXISTS settings")
