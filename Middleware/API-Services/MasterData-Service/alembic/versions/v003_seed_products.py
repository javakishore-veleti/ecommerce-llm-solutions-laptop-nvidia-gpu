"""Seed products and bundle mappings

Revision ID: v003
Revises: v002
"""
from alembic import op

revision = "v003"
down_revision = "v002"


def upgrade() -> None:
    # Single products
    op.execute("INSERT INTO product (product_name, product_code, product_level, status) VALUES ('YConnect', 'YCONNECT', 'Single', 'Active') ON CONFLICT (product_code) DO NOTHING")
    op.execute("INSERT INTO product (product_name, product_code, product_level, status) VALUES ('YConnect Plus', 'YCONNECT_PLUS', 'Single', 'Active') ON CONFLICT (product_code) DO NOTHING")
    op.execute("INSERT INTO product (product_name, product_code, product_level, status) VALUES ('YProtect', 'YPROTECT', 'Single', 'Active') ON CONFLICT (product_code) DO NOTHING")
    op.execute("INSERT INTO product (product_name, product_code, product_level, status) VALUES ('YSuperPower', 'YSUPERPOWER', 'Single', 'Active') ON CONFLICT (product_code) DO NOTHING")
    # Bundled products
    op.execute("INSERT INTO product (product_name, product_code, product_level, status) VALUES ('OneProduct', 'ONE_PRODUCT', 'Bundled', 'Active') ON CONFLICT (product_code) DO NOTHING")
    op.execute("INSERT INTO product (product_name, product_code, product_level, status) VALUES ('OneProductSuper', 'ONE_PRODUCT_SUPER', 'Bundled', 'Active') ON CONFLICT (product_code) DO NOTHING")
    # Bundle mappings
    op.execute("INSERT INTO product_bundles (product_id, contains_product_id, status) SELECT p.id, c.id, 'Active' FROM product p, product c WHERE p.product_code = 'ONE_PRODUCT' AND c.product_code = 'YCONNECT_PLUS' ON CONFLICT DO NOTHING")
    op.execute("INSERT INTO product_bundles (product_id, contains_product_id, status) SELECT p.id, c.id, 'Active' FROM product p, product c WHERE p.product_code = 'ONE_PRODUCT' AND c.product_code = 'YPROTECT' ON CONFLICT DO NOTHING")
    op.execute("INSERT INTO product_bundles (product_id, contains_product_id, status) SELECT p.id, c.id, 'Active' FROM product p, product c WHERE p.product_code = 'ONE_PRODUCT_SUPER' AND c.product_code = 'YCONNECT_PLUS' ON CONFLICT DO NOTHING")
    op.execute("INSERT INTO product_bundles (product_id, contains_product_id, status) SELECT p.id, c.id, 'Active' FROM product p, product c WHERE p.product_code = 'ONE_PRODUCT_SUPER' AND c.product_code = 'YPROTECT' ON CONFLICT DO NOTHING")
    op.execute("INSERT INTO product_bundles (product_id, contains_product_id, status) SELECT p.id, c.id, 'Active' FROM product p, product c WHERE p.product_code = 'ONE_PRODUCT_SUPER' AND c.product_code = 'YSUPERPOWER' ON CONFLICT DO NOTHING")
    # Country-product mappings
    op.execute("INSERT INTO country_products (country_code, product_id, status) SELECT 'US', id, 'Active' FROM product ON CONFLICT (country_code, product_id) DO NOTHING")
    op.execute("INSERT INTO country_products (country_code, product_id, status) SELECT 'CA', id, 'Active' FROM product ON CONFLICT (country_code, product_id) DO NOTHING")
    op.execute("INSERT INTO country_products (country_code, product_id, status) SELECT 'MX', id, 'Active' FROM product ON CONFLICT (country_code, product_id) DO NOTHING")


def downgrade() -> None:
    op.execute("DELETE FROM country_products")
    op.execute("DELETE FROM product_bundles")
    op.execute("DELETE FROM product")
