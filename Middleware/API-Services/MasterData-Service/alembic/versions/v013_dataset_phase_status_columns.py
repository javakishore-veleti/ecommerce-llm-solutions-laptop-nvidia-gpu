"""Replace single status/endpoint columns with per-phase status and endpoint refs

Revision ID: v013
Revises: v012
"""
from alembic import op

revision = "v013"
down_revision = "v012"


def upgrade() -> None:
    # Add per-phase status and endpoint columns
    op.execute("""
        ALTER TABLE dataset
            ADD COLUMN raw_data_import_status VARCHAR(50) NOT NULL DEFAULT 'data_never_imported',
            ADD COLUMN raw_data_import_endpoint_id INTEGER REFERENCES app_end_point_def(id),
            ADD COLUMN raw_data_persist_status VARCHAR(50) NOT NULL DEFAULT 'data_never_persisted',
            ADD COLUMN raw_data_persist_endpoint_id INTEGER REFERENCES app_end_point_def(id),
            ADD COLUMN vector_db_index_status VARCHAR(50) NOT NULL DEFAULT 'index_never_created',
            ADD COLUMN vector_db_index_name VARCHAR(255),
            ADD COLUMN vector_db_endpoint_id INTEGER REFERENCES app_end_point_def(id),
            ADD COLUMN datalake_status VARCHAR(50) NOT NULL DEFAULT 'data_never_exported',
            ADD COLUMN datalake_endpoint_id INTEGER REFERENCES app_end_point_def(id)
    """)

    # Drop old endpoint columns (endpoints are NULL until pipelines link them)
    # Do NOT migrate old FKs — dataset starts with no endpoint links
    op.execute("""
        ALTER TABLE dataset
            DROP COLUMN IF EXISTS status,
            DROP COLUMN IF EXISTS source_endpoint_id,
            DROP COLUMN IF EXISTS destination_endpoint_id,
            DROP COLUMN IF EXISTS storage_endpoint_id
    """)

    # Indexes for the new status columns
    op.execute("CREATE INDEX IF NOT EXISTS idx_dataset_raw_import_status ON dataset(raw_data_import_status)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_dataset_raw_persist_status ON dataset(raw_data_persist_status)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_dataset_vector_db_status ON dataset(vector_db_index_status)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_dataset_datalake_status ON dataset(datalake_status)")

    # Drop old status index
    op.execute("DROP INDEX IF EXISTS idx_dataset_status")

    # Fix description to not include row count (row count is a dynamic field)
    op.execute("""
        UPDATE dataset
        SET description = 'Nike product catalog from HuggingFace. One row per product size per country with pricing, stock, and availability.'
        WHERE name = 'nike_products_66k'
    """)


def downgrade() -> None:
    op.execute("""
        ALTER TABLE dataset
            ADD COLUMN status VARCHAR(50) NOT NULL DEFAULT 'pending',
            ADD COLUMN source_endpoint_id INTEGER REFERENCES app_end_point_def(id),
            ADD COLUMN destination_endpoint_id INTEGER REFERENCES app_end_point_def(id),
            ADD COLUMN storage_endpoint_id INTEGER REFERENCES app_end_point_def(id)
    """)
    op.execute("""
        UPDATE dataset
        SET source_endpoint_id = raw_data_import_endpoint_id,
            destination_endpoint_id = raw_data_persist_endpoint_id
        WHERE raw_data_import_endpoint_id IS NOT NULL
    """)
    op.execute("""
        ALTER TABLE dataset
            DROP COLUMN IF EXISTS raw_data_import_status,
            DROP COLUMN IF EXISTS raw_data_import_endpoint_id,
            DROP COLUMN IF EXISTS raw_data_persist_status,
            DROP COLUMN IF EXISTS raw_data_persist_endpoint_id,
            DROP COLUMN IF EXISTS vector_db_index_status,
            DROP COLUMN IF EXISTS vector_db_index_name,
            DROP COLUMN IF EXISTS vector_db_endpoint_id,
            DROP COLUMN IF EXISTS datalake_status,
            DROP COLUMN IF EXISTS datalake_endpoint_id
    """)
    op.execute("CREATE INDEX IF NOT EXISTS idx_dataset_status ON dataset(status)")
