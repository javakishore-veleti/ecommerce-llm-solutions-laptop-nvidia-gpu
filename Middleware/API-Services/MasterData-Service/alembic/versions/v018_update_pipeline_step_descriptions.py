"""Update pipeline_steps_json descriptions to reflect target product data model

Revision ID: v018
Revises: v017
"""
from alembic import op

revision = "v018"
down_revision = "v017"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("""
        UPDATE dataset
        SET pipeline_steps_json = '[
            {"seq": 1, "name": "Download Dataset", "workflow_id": "nike_products_66k_01_download_dag", "description": "Download Nike Products CSV from HuggingFace to local storage", "type": "download", "endpoint_id": 4},
            {"seq": 2, "name": "Transform & Persist to Product Model", "workflow_id": "nike_products_66k_02_postgres_ingest_dag", "description": "Transform Nike CSV into product, product_variant, product_variant_metadata, and product_rate_plan tables in masterdata schema", "type": "ingest"},
            {"seq": 3, "name": "Create ChromaDB Collection", "workflow_id": "nike_products_66k_03_chromadb_collection_dag", "description": "Create ChromaDB collection for Nike product vector embeddings", "type": "vector_store"},
            {"seq": 4, "name": "Generate ChromaDB Embeddings", "workflow_id": "nike_products_66k_04_chromadb_embeddings_dag", "description": "Generate product embeddings from Nike product data and store in ChromaDB", "type": "embeddings"},
            {"seq": 5, "name": "Generate PgVector Embeddings", "workflow_id": "nike_products_66k_05_pgvector_embeddings_dag", "description": "Generate product embeddings from Nike product data and store in PgVector", "type": "embeddings"}
        ]'::jsonb,
        updated_at = NOW()
        WHERE name = 'nike_products_66k'
    """)


def downgrade() -> None:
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
