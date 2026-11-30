"""Create app_end_point_def table

Revision ID: v007
Revises: v006
"""
from alembic import op

revision = "v007"
down_revision = "v006"


def upgrade() -> None:
    op.execute("""
        CREATE TABLE IF NOT EXISTS app_end_point_def (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            description TEXT,
            end_point_type VARCHAR(100) NOT NULL,
            source_location VARCHAR(500),
            destination_location VARCHAR(500),
            category VARCHAR(255),
            sub_category VARCHAR(255),
            primary_tag VARCHAR(255),
            secondary_tag VARCHAR(255),
            third_tag VARCHAR(255),
            other_tags_json_list JSONB,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        )
    """)
    op.execute("CREATE INDEX IF NOT EXISTS idx_aepd_category ON app_end_point_def(category)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_aepd_end_point_type ON app_end_point_def(end_point_type)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_aepd_updated_at ON app_end_point_def(updated_at)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_aepd_name ON app_end_point_def(name)")


def downgrade() -> None:
    op.execute("DROP TABLE IF EXISTS app_end_point_def")
