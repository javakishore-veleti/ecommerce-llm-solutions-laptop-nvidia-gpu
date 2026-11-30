"""Seed subscriptions

Revision ID: v004
Revises: v003
"""
from alembic import op

revision = "v004"
down_revision = "v003"


def upgrade() -> None:
    op.execute("INSERT INTO subscription (subscription_name, subscription_code, customer_type, status) VALUES ('Individual Basic', 'IND_BASIC', 'Individual', 'Active') ON CONFLICT (subscription_code) DO NOTHING")
    op.execute("INSERT INTO subscription (subscription_name, subscription_code, customer_type, status) VALUES ('Individual Premium', 'IND_PREMIUM', 'Individual', 'Active') ON CONFLICT (subscription_code) DO NOTHING")
    op.execute("INSERT INTO subscription (subscription_name, subscription_code, customer_type, status) VALUES ('Business Starter', 'BIZ_STARTER', 'Business', 'Active') ON CONFLICT (subscription_code) DO NOTHING")
    op.execute("INSERT INTO subscription (subscription_name, subscription_code, customer_type, status) VALUES ('Business Pro', 'BIZ_PRO', 'Business', 'Active') ON CONFLICT (subscription_code) DO NOTHING")
    op.execute("INSERT INTO subscription (subscription_name, subscription_code, customer_type, status) VALUES ('Business Enterprise', 'BIZ_ENTERPRISE', 'Business', 'Active') ON CONFLICT (subscription_code) DO NOTHING")
    op.execute("INSERT INTO subscription (subscription_name, subscription_code, customer_type, status) VALUES ('Fleet Standard', 'FLEET_STD', 'Fleet', 'Active') ON CONFLICT (subscription_code) DO NOTHING")
    op.execute("INSERT INTO subscription (subscription_name, subscription_code, customer_type, status) VALUES ('Fleet Premium', 'FLEET_PREMIUM', 'Fleet', 'Active') ON CONFLICT (subscription_code) DO NOTHING")
    op.execute("INSERT INTO subscription (subscription_name, subscription_code, customer_type, status) VALUES ('Partner Basic', 'PARTNER_BASIC', 'Partner', 'Active') ON CONFLICT (subscription_code) DO NOTHING")
    op.execute("INSERT INTO subscription (subscription_name, subscription_code, customer_type, status) VALUES ('Partner Advanced', 'PARTNER_ADVANCED', 'Partner', 'Active') ON CONFLICT (subscription_code) DO NOTHING")
    op.execute("INSERT INTO subscription (subscription_name, subscription_code, customer_type, status) VALUES ('Employee Standard', 'EMP_STD', 'CompanyEmployee', 'Active') ON CONFLICT (subscription_code) DO NOTHING")
    op.execute("INSERT INTO subscription (subscription_name, subscription_code, customer_type, status) VALUES ('Employee Premium', 'EMP_PREMIUM', 'CompanyEmployee', 'Active') ON CONFLICT (subscription_code) DO NOTHING")
    op.execute("INSERT INTO subscription (subscription_name, subscription_code, customer_type, status) VALUES ('Partner Employee Basic', 'PEMP_BASIC', 'PartnerEmployee', 'Active') ON CONFLICT (subscription_code) DO NOTHING")
    op.execute("INSERT INTO subscription (subscription_name, subscription_code, customer_type, status) VALUES ('Partner Employee Pro', 'PEMP_PRO', 'PartnerEmployee', 'Active') ON CONFLICT (subscription_code) DO NOTHING")


def downgrade() -> None:
    op.execute("DELETE FROM subscription")
