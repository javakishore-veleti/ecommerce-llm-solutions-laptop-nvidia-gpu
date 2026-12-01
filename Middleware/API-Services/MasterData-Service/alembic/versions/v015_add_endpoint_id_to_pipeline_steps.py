"""Add endpoint_id to pipeline_steps_json entries for nike_products_66k

Revision ID: v015
Revises: v014
"""
from alembic import op

revision = "v015"
down_revision = "v014"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("""
        UPDATE dataset
        SET pipeline_steps_json = '[
            {"seq": 1, "name": "Download Dataset", "workflow_id": "nike_products_66k_01_download_dag", "description": "Download CSV from HuggingFace to local storage", "type": "download", "endpoint_id": 4},
            {"seq": 2, "name": "Ingest to PostgreSQL", "workflow_id": "nike_products_66k_02_postgres_ingest_dag", "description": "Parse CSV and UPSERT rows into PostgreSQL via MasterData API", "type": "ingest"},
            {"seq": 3, "name": "Create ChromaDB Collection", "workflow_id": "nike_products_66k_03_chromadb_collection_dag", "description": "Create ChromaDB collection schema for vector embeddings", "type": "vector_store"},
            {"seq": 4, "name": "Generate ChromaDB Embeddings", "workflow_id": "nike_products_66k_04_chromadb_embeddings_dag", "description": "Generate and store product embeddings in ChromaDB", "type": "embeddings"},
            {"seq": 5, "name": "Generate PgVector Embeddings", "workflow_id": "nike_products_66k_05_pgvector_embeddings_dag", "description": "Generate and store product embeddings in PgVector", "type": "embeddings"}
        ]'::jsonb,
        updated_at = NOW()
        WHERE name = 'nike_products_66k'
    """)


def downgrade() -> None:
    op.execute("""
        UPDATE dataset
        SET pipeline_steps_json = '[
            {"seq": 1, "name": "Download Dataset", "workflow_id": "nike_products_66k_01_download_dag", "description": "Download CSV from HuggingFace to local storage", "type": "download"},
            {"seq": 2, "name": "Ingest to PostgreSQL", "workflow_id": "nike_products_66k_02_postgres_ingest_dag", "description": "Parse CSV and UPSERT rows into PostgreSQL via MasterData API", "type": "ingest"},
            {"seq": 3, "name": "Create ChromaDB Collection", "workflow_id": "nike_products_66k_03_chromadb_collection_dag", "description": "Create ChromaDB collection schema for vector embeddings", "type": "vector_store"},
            {"seq": 4, "name": "Generate ChromaDB Embeddings", "workflow_id": "nike_products_66k_04_chromadb_embeddings_dag", "description": "Generate and store product embeddings in ChromaDB", "type": "embeddings"},
            {"seq": 5, "name": "Generate PgVector Embeddings", "workflow_id": "nike_products_66k_05_pgvector_embeddings_dag", "description": "Generate and store product embeddings in PgVector", "type": "embeddings"}
        ]'::jsonb,
        updated_at = NOW()
        WHERE name = 'nike_products_66k'
    """)
