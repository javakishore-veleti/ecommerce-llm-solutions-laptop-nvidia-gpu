-- V002: Seed sample customers (SQLite)

-- Individual customers
INSERT OR IGNORE INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('john.doe', 'John', 'Doe', 'john.doe@example.com', 'Individual', 'Active');

INSERT OR IGNORE INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('jane.smith', 'Jane', 'Smith', 'jane.smith@example.com', 'Individual', 'Active');

-- Business customer
INSERT OR IGNORE INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('acme.corp', 'Acme', 'Corporation', 'admin@acme.com', 'Business', 'Active');

-- Fleet customer
INSERT OR IGNORE INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('fleet.mgr', 'Fleet', 'Manager', 'fleet@logistics.com', 'Fleet', 'Active');

-- Partner customer
INSERT OR IGNORE INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('partner.one', 'Partner', 'One', 'contact@partner1.com', 'Partner', 'Active');

-- CompanyEmployee customer
INSERT OR IGNORE INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('emp.alice', 'Alice', 'Johnson', 'alice.j@company.com', 'CompanyEmployee', 'Active');

-- PartnerEmployee customer
INSERT OR IGNORE INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('pemp.bob', 'Bob', 'Williams', 'bob.w@partner1.com', 'PartnerEmployee', 'Active');

-- Sample customer subscriptions (subscription_id references MasterData subscription IDs)
-- john.doe: Individual Basic subscription with YConnect product
INSERT OR IGNORE INTO customer_subscriptions (customer_id, subscription_id, product_id, status)
SELECT c.id, 1, 1, 'Active' FROM customer c WHERE c.username = 'john.doe';

-- jane.smith: Individual Premium subscription with OneProduct (bundled)
INSERT OR IGNORE INTO customer_subscriptions (customer_id, subscription_id, product_id, status)
SELECT c.id, 2, 5, 'Active' FROM customer c WHERE c.username = 'jane.smith';

-- acme.corp: Business Pro subscription with OneProductSuper (bundled)
INSERT OR IGNORE INTO customer_subscriptions (customer_id, subscription_id, product_id, status)
SELECT c.id, 4, 6, 'Active' FROM customer c WHERE c.username = 'acme.corp';
