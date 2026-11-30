"""Seed app_end_point_def with initial data

Revision ID: v008
Revises: v007
"""
from alembic import op

revision = "v008"
down_revision = "v007"


def upgrade() -> None:
    op.execute("""
        INSERT INTO app_end_point_def (name, description, end_point_type, source_location, destination_location, category, sub_category, primary_tag)
        VALUES
          ('Downloads Base Folder', 'Root folder for all dataset downloads on the local file system.', 'local_file_system', NULL, '/data/downloads', 'Downloads', NULL, 'storage'),
          ('Nike Products 66K Dataset Folder', 'Local folder holding the Nike Products 66K CSV dataset downloaded from HuggingFace.', 'local_file_system', 'https://huggingface.co/datasets/mlostandfound1/Nike-Products-66K', '/data/downloads/nike_products_66k', 'Nike Products', 'Nike Products 66K', 'dataset'),
          ('Nike Products 66K CSV File', 'The CSV file containing 66K Nike product records.', 'local_file_system', 'https://huggingface.co/datasets/mlostandfound1/Nike-Products-66K', '/data/downloads/nike_products_66k/nike_products.csv', 'Nike Products', 'Nike Products 66K', 'csv'),
          ('HuggingFace Nike Products 66K', 'HuggingFace partner API endpoint for the Nike Products 66K dataset.', 'partner_api', 'https://huggingface.co/datasets/mlostandfound1/Nike-Products-66K', NULL, 'Nike Products', 'Nike Products 66K', 'huggingface')
        ON CONFLICT DO NOTHING
    """)


def downgrade() -> None:
    op.execute("DELETE FROM app_end_point_def WHERE name IN ('Downloads Base Folder', 'Nike Products 66K Dataset Folder', 'Nike Products 66K CSV File', 'HuggingFace Nike Products 66K')")
