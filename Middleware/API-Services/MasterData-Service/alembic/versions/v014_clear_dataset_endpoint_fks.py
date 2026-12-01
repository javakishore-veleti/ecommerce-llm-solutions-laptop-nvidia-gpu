"""Clear pre-linked endpoint FKs — endpoints should be NULL until pipelines run

Revision ID: v014
Revises: v013
"""
from alembic import op

revision = "v014"
down_revision = "v013"


def upgrade() -> None:
    op.execute("""
        UPDATE dataset
        SET raw_data_import_endpoint_id = NULL,
            raw_data_persist_endpoint_id = NULL,
            vector_db_endpoint_id = NULL,
            datalake_endpoint_id = NULL,
            updated_at = NOW()
    """)


def downgrade() -> None:
    pass
