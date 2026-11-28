-- V003: Seed products (PostgreSQL)

-- Single products
INSERT INTO product (product_name, product_code, product_level, status)
VALUES ('YConnect', 'YCONNECT', 'Single', 'Active')
ON CONFLICT (product_code) DO NOTHING;

INSERT INTO product (product_name, product_code, product_level, status)
VALUES ('YConnect Plus', 'YCONNECT_PLUS', 'Single', 'Active')
ON CONFLICT (product_code) DO NOTHING;

INSERT INTO product (product_name, product_code, product_level, status)
VALUES ('YProtect', 'YPROTECT', 'Single', 'Active')
ON CONFLICT (product_code) DO NOTHING;

INSERT INTO product (product_name, product_code, product_level, status)
VALUES ('YSuperPower', 'YSUPERPOWER', 'Single', 'Active')
ON CONFLICT (product_code) DO NOTHING;

-- Bundled products
INSERT INTO product (product_name, product_code, product_level, status)
VALUES ('OneProduct', 'ONE_PRODUCT', 'Bundled', 'Active')
ON CONFLICT (product_code) DO NOTHING;

INSERT INTO product (product_name, product_code, product_level, status)
VALUES ('OneProductSuper', 'ONE_PRODUCT_SUPER', 'Bundled', 'Active')
ON CONFLICT (product_code) DO NOTHING;

-- Bundle mappings: OneProduct = YConnect Plus + YProtect
INSERT INTO product_bundles (product_id, contains_product_id, status)
SELECT p.id, c.id, 'Active'
FROM product p, product c
WHERE p.product_code = 'ONE_PRODUCT' AND c.product_code = 'YCONNECT_PLUS'
ON CONFLICT DO NOTHING;

INSERT INTO product_bundles (product_id, contains_product_id, status)
SELECT p.id, c.id, 'Active'
FROM product p, product c
WHERE p.product_code = 'ONE_PRODUCT' AND c.product_code = 'YPROTECT'
ON CONFLICT DO NOTHING;

-- Bundle mappings: OneProductSuper = YConnect Plus + YProtect + YSuperPower
INSERT INTO product_bundles (product_id, contains_product_id, status)
SELECT p.id, c.id, 'Active'
FROM product p, product c
WHERE p.product_code = 'ONE_PRODUCT_SUPER' AND c.product_code = 'YCONNECT_PLUS'
ON CONFLICT DO NOTHING;

INSERT INTO product_bundles (product_id, contains_product_id, status)
SELECT p.id, c.id, 'Active'
FROM product p, product c
WHERE p.product_code = 'ONE_PRODUCT_SUPER' AND c.product_code = 'YPROTECT'
ON CONFLICT DO NOTHING;

INSERT INTO product_bundles (product_id, contains_product_id, status)
SELECT p.id, c.id, 'Active'
FROM product p, product c
WHERE p.product_code = 'ONE_PRODUCT_SUPER' AND c.product_code = 'YSUPERPOWER'
ON CONFLICT DO NOTHING;

-- Country-product mappings: all products available in US, CA, MX
INSERT INTO country_products (country_code, product_id, status)
SELECT 'US', id, 'Active' FROM product
ON CONFLICT (country_code, product_id) DO NOTHING;

INSERT INTO country_products (country_code, product_id, status)
SELECT 'CA', id, 'Active' FROM product
ON CONFLICT (country_code, product_id) DO NOTHING;

INSERT INTO country_products (country_code, product_id, status)
SELECT 'MX', id, 'Active' FROM product
ON CONFLICT (country_code, product_id) DO NOTHING;
