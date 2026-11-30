"""Create wf_exec_log table

Revision ID: v001
Revises: None
"""
from alembic import op

revision = "v001"
down_revision = None


def upgrade() -> None:
    op.execute("""
        CREATE TABLE IF NOT EXISTS wf_exec_log (
            id SERIAL PRIMARY KEY,
            wf_id VARCHAR(255) NOT NULL,
            wf_engine VARCHAR(50) NOT NULL DEFAULT 'airflow',
            dataset_category VARCHAR(100),
            dataset_sub_category VARCHAR(100),
            started_at TIMESTAMP NOT NULL DEFAULT NOW(),
            final_status_dt TIMESTAMP,
            final_status VARCHAR(50),
            status VARCHAR(50) NOT NULL DEFAULT 'running',
            purpose VARCHAR(255),
            input_data_json JSONB,
            runtime_data_json JSONB,
            comments_json JSONB
        )
    """)
    op.execute("CREATE INDEX IF NOT EXISTS idx_wf_exec_log_wf_id ON wf_exec_log(wf_id)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_wf_exec_log_wf_engine ON wf_exec_log(wf_engine)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_wf_exec_log_dataset_category ON wf_exec_log(dataset_category)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_wf_exec_log_dataset_sub_category ON wf_exec_log(dataset_sub_category)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_wf_exec_log_status ON wf_exec_log(status)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_wf_exec_log_started_at ON wf_exec_log(started_at)")


def downgrade() -> None:
    op.execute("DROP TABLE IF EXISTS wf_exec_log")
