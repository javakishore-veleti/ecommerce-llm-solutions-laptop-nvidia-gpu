-- V003: Seed products (SQLite)

-- Single products
INSERT OR IGNORE INTO product (product_name, product_code, product_level, status)
VALUES ('YConnect', 'YCONNECT', 'Single', 'Active');

INSERT OR IGNORE INTO product (product_name, product_code, product_level, status)
VALUES ('YConnect Plus', 'YCONNECT_PLUS', 'Single', 'Active');

INSERT OR IGNORE INTO product (product_name, product_code, product_level, status)
VALUES ('YProtect', 'YPROTECT', 'Single', 'Active');

INSERT OR IGNORE INTO product (product_name, product_code, product_level, status)
VALUES ('YSuperPower', 'YSUPERPOWER', 'Single', 'Active');

-- Bundled products
INSERT OR IGNORE INTO product (product_name, product_code, product_level, status)
VALUES ('OneProduct', 'ONE_PRODUCT', 'Bundled', 'Active');

INSERT OR IGNORE INTO product (product_name, product_code, product_level, status)
VALUES ('OneProductSuper', 'ONE_PRODUCT_SUPER', 'Bundled', 'Active');

-- Bundle mappings: OneProduct = YConnect Plus + YProtect
INSERT OR IGNORE INTO product_bundles (product_id, contains_product_id, status)
SELECT p.id, c.id, 'Active'
FROM product p, product c
WHERE p.product_code = 'ONE_PRODUCT' AND c.product_code = 'YCONNECT_PLUS';

INSERT OR IGNORE INTO product_bundles (product_id, contains_product_id, status)
SELECT p.id, c.id, 'Active'
FROM product p, product c
WHERE p.product_code = 'ONE_PRODUCT' AND c.product_code = 'YPROTECT';

-- Bundle mappings: OneProductSuper = YConnect Plus + YProtect + YSuperPower
INSERT OR IGNORE INTO product_bundles (product_id, contains_product_id, status)
SELECT p.id, c.id, 'Active'
FROM product p, product c
WHERE p.product_code = 'ONE_PRODUCT_SUPER' AND c.product_code = 'YCONNECT_PLUS';

INSERT OR IGNORE INTO product_bundles (product_id, contains_product_id, status)
SELECT p.id, c.id, 'Active'
FROM product p, product c
WHERE p.product_code = 'ONE_PRODUCT_SUPER' AND c.product_code = 'YPROTECT';

INSERT OR IGNORE INTO product_bundles (product_id, contains_product_id, status)
SELECT p.id, c.id, 'Active'
FROM product p, product c
WHERE p.product_code = 'ONE_PRODUCT_SUPER' AND c.product_code = 'YSUPERPOWER';

-- Country-product mappings: all products available in US, CA, MX
INSERT OR IGNORE INTO country_products (country_code, product_id, status)
SELECT 'US', id, 'Active' FROM product;

INSERT OR IGNORE INTO country_products (country_code, product_id, status)
SELECT 'CA', id, 'Active' FROM product;

INSERT OR IGNORE INTO country_products (country_code, product_id, status)
SELECT 'MX', id, 'Active' FROM product;
