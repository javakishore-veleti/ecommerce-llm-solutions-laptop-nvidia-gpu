-- V002: Seed sample customers (PostgreSQL)

-- Individual customers
INSERT INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('john.doe', 'John', 'Doe', 'john.doe@example.com', 'Individual', 'Active')
ON CONFLICT (username) DO NOTHING;

INSERT INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('jane.smith', 'Jane', 'Smith', 'jane.smith@example.com', 'Individual', 'Active')
ON CONFLICT (username) DO NOTHING;

-- Business customer
INSERT INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('acme.corp', 'Acme', 'Corporation', 'admin@acme.com', 'Business', 'Active')
ON CONFLICT (username) DO NOTHING;

-- Fleet customer
INSERT INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('fleet.mgr', 'Fleet', 'Manager', 'fleet@logistics.com', 'Fleet', 'Active')
ON CONFLICT (username) DO NOTHING;

-- Partner customer
INSERT INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('partner.one', 'Partner', 'One', 'contact@partner1.com', 'Partner', 'Active')
ON CONFLICT (username) DO NOTHING;

-- CompanyEmployee customer
INSERT INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('emp.alice', 'Alice', 'Johnson', 'alice.j@company.com', 'CompanyEmployee', 'Active')
ON CONFLICT (username) DO NOTHING;

-- PartnerEmployee customer
INSERT INTO customer (username, first_name, last_name, email, customer_type, status)
VALUES ('pemp.bob', 'Bob', 'Williams', 'bob.w@partner1.com', 'PartnerEmployee', 'Active')
ON CONFLICT (username) DO NOTHING;

-- Sample customer subscriptions
INSERT INTO customer_subscriptions (customer_id, subscription_id, product_id, status)
SELECT c.id, 1, 1, 'Active' FROM customer c WHERE c.username = 'john.doe'
ON CONFLICT DO NOTHING;

INSERT INTO customer_subscriptions (customer_id, subscription_id, product_id, status)
SELECT c.id, 2, 5, 'Active' FROM customer c WHERE c.username = 'jane.smith'
ON CONFLICT DO NOTHING;

INSERT INTO customer_subscriptions (customer_id, subscription_id, product_id, status)
SELECT c.id, 4, 6, 'Active' FROM customer c WHERE c.username = 'acme.corp'
ON CONFLICT DO NOTHING;
