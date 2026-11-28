-- V004: Seed subscriptions (PostgreSQL)

-- Individual subscriptions
INSERT INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Individual Basic', 'IND_BASIC', 'Individual', 'Active')
ON CONFLICT (subscription_code) DO NOTHING;

INSERT INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Individual Premium', 'IND_PREMIUM', 'Individual', 'Active')
ON CONFLICT (subscription_code) DO NOTHING;

-- Business subscriptions
INSERT INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Business Starter', 'BIZ_STARTER', 'Business', 'Active')
ON CONFLICT (subscription_code) DO NOTHING;

INSERT INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Business Pro', 'BIZ_PRO', 'Business', 'Active')
ON CONFLICT (subscription_code) DO NOTHING;

INSERT INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Business Enterprise', 'BIZ_ENTERPRISE', 'Business', 'Active')
ON CONFLICT (subscription_code) DO NOTHING;

-- Fleet subscriptions
INSERT INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Fleet Standard', 'FLEET_STD', 'Fleet', 'Active')
ON CONFLICT (subscription_code) DO NOTHING;

INSERT INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Fleet Premium', 'FLEET_PREMIUM', 'Fleet', 'Active')
ON CONFLICT (subscription_code) DO NOTHING;

-- Partner subscriptions
INSERT INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Partner Basic', 'PARTNER_BASIC', 'Partner', 'Active')
ON CONFLICT (subscription_code) DO NOTHING;

INSERT INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Partner Advanced', 'PARTNER_ADVANCED', 'Partner', 'Active')
ON CONFLICT (subscription_code) DO NOTHING;

-- CompanyEmployee subscriptions
INSERT INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Employee Standard', 'EMP_STD', 'CompanyEmployee', 'Active')
ON CONFLICT (subscription_code) DO NOTHING;

INSERT INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Employee Premium', 'EMP_PREMIUM', 'CompanyEmployee', 'Active')
ON CONFLICT (subscription_code) DO NOTHING;

-- PartnerEmployee subscriptions
INSERT INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Partner Employee Basic', 'PEMP_BASIC', 'PartnerEmployee', 'Active')
ON CONFLICT (subscription_code) DO NOTHING;

INSERT INTO subscription (subscription_name, subscription_code, customer_type, status)
VALUES ('Partner Employee Pro', 'PEMP_PRO', 'PartnerEmployee', 'Active')
ON CONFLICT (subscription_code) DO NOTHING;
