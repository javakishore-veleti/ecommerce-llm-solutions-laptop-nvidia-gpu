"""Create dataset table with references to app_end_point_def

Revision ID: v011
Revises: v010
"""
from alembic import op

revision = "v011"
down_revision = "v010"


def upgrade() -> None:
    op.execute("""
        CREATE TABLE IF NOT EXISTS dataset (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            display_name VARCHAR(255) NOT NULL,
            description TEXT,
            category VARCHAR(255) NOT NULL,
            sub_category VARCHAR(255),
            status VARCHAR(50) NOT NULL DEFAULT 'active',
            source_endpoint_id INTEGER REFERENCES app_end_point_def(id),
            destination_endpoint_id INTEGER REFERENCES app_end_point_def(id),
            storage_endpoint_id INTEGER REFERENCES app_end_point_def(id),
            db_schema VARCHAR(255),
            db_table VARCHAR(255),
            total_rows INTEGER DEFAULT 0,
            pipeline_steps_json JSONB,
            config_json JSONB,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
            CONSTRAINT uq_dataset_name UNIQUE (name)
        )
    """)
    op.execute("CREATE INDEX IF NOT EXISTS idx_dataset_category ON dataset(category)")
    op.execute("CREATE INDEX IF NOT EXISTS idx_dataset_status ON dataset(status)")

    # Seed Nike Products 66K dataset — no endpoint links yet (endpoints get linked when pipelines run)
    op.execute("""
        INSERT INTO dataset (
            name, display_name, description, category, sub_category, status,
            db_schema, db_table, total_rows,
            pipeline_steps_json
        )
        VALUES (
            'nike_products_66k',
            'Nike Products 66K',
            'Nike product catalog from HuggingFace. One row per product size per country with pricing, stock, and availability.',
            'Nike Products',
            'Nike Products 66K',
            'pending',
            'nike_products_66k',
            'sizes',
            0,
            '[
                {"seq": 1, "name": "Download Dataset", "workflow_id": "nike_products_66k_01_download_dag", "description": "Download CSV from HuggingFace to local storage", "type": "download"},
                {"seq": 2, "name": "Ingest to PostgreSQL", "workflow_id": "nike_products_66k_02_postgres_ingest_dag", "description": "Parse CSV and UPSERT rows into PostgreSQL via MasterData API", "type": "ingest"},
                {"seq": 3, "name": "Create ChromaDB Collection", "workflow_id": "nike_products_66k_03_chromadb_collection_dag", "description": "Create ChromaDB collection schema for vector embeddings", "type": "vector_store"},
                {"seq": 4, "name": "Generate ChromaDB Embeddings", "workflow_id": "nike_products_66k_04_chromadb_embeddings_dag", "description": "Generate and store product embeddings in ChromaDB", "type": "embeddings"},
                {"seq": 5, "name": "Generate PgVector Embeddings", "workflow_id": "nike_products_66k_05_pgvector_embeddings_dag", "description": "Generate and store product embeddings in PgVector", "type": "embeddings"}
            ]'::jsonb
        )
        ON CONFLICT (name) DO NOTHING
    """)


def downgrade() -> None:
    op.execute("DROP TABLE IF EXISTS dataset")
