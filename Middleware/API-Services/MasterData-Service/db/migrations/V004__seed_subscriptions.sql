-- V004: Seed subscriptions (SQLite)

-- Individual subscriptions
INSERT OR IGNORE INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Individual Basic', 'IND_BASIC', 'Individual', 'Active');

INSERT OR IGNORE INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Individual Premium', 'IND_PREMIUM', 'Individual', 'Active');

-- Business subscriptions
INSERT OR IGNORE INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Business Starter', 'BIZ_STARTER', 'Business', 'Active');

INSERT OR IGNORE INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Business Pro', 'BIZ_PRO', 'Business', 'Active');

INSERT OR IGNORE INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Business Enterprise', 'BIZ_ENTERPRISE', 'Business', 'Active');

-- Fleet subscriptions
INSERT OR IGNORE INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Fleet Standard', 'FLEET_STD', 'Fleet', 'Active');

INSERT OR IGNORE INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Fleet Premium', 'FLEET_PREMIUM', 'Fleet', 'Active');

-- Partner subscriptions
INSERT OR IGNORE INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Partner Basic', 'PARTNER_BASIC', 'Partner', 'Active');

INSERT OR IGNORE INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Partner Advanced', 'PARTNER_ADVANCED', 'Partner', 'Active');

-- CompanyEmployee subscriptions
INSERT OR IGNORE INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Employee Standard', 'EMP_STD', 'CompanyEmployee', 'Active');

INSERT OR IGNORE INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Employee Premium', 'EMP_PREMIUM', 'CompanyEmployee', 'Active');

-- PartnerEmployee subscriptions
INSERT OR IGNORE INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Partner Employee Basic', 'PEMP_BASIC', 'PartnerEmployee', 'Active');

INSERT OR IGNORE INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Partner Employee Pro', 'PEMP_PRO', 'PartnerEmployee', 'Active');
