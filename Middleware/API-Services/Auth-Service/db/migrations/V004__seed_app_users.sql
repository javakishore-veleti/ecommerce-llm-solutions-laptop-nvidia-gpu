-- V004: Seed default app_user records
INSERT OR IGNORE INTO app_user (email, username, password, first_name, last_name, user_type, main_role, is_active)
VALUES ('admin@ecommerce.local', 'admin', 'admin123', 'Admin', 'User', 'Individual', 'Admin', 1);

INSERT OR IGNORE INTO app_user (email, username, password, first_name, last_name, user_type, main_role, is_active)
VALUES ('testuser@ecommerce.local', 'testuser', 'test123', 'Test', 'User', 'Individual', 'User', 1);
