"""Create airflow_sync_history table

Revision ID: v002
Revises: v001
"""
from alembic import op

revision = "v002"
down_revision = "v001"


def upgrade() -> None:
    op.execute("""
        CREATE TABLE IF NOT EXISTS airflow_sync_history (
            id SERIAL PRIMARY KEY,
            synced_count INT NOT NULL DEFAULT 0,
            failed_count INT NOT NULL DEFAULT 0,
            synced_at TIMESTAMP NOT NULL DEFAULT NOW()
        )
    """)


def downgrade() -> None:
    op.execute("DROP TABLE IF EXISTS airflow_sync_history")
