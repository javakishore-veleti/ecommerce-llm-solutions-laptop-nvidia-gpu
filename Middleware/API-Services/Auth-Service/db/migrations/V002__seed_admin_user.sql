-- V002: Seed default users (simple passwords for local dev)
-- admin / admin123
INSERT OR IGNORE INTO users (username, password_hash, is_active)
VALUES ('admin', 'admin123', 1);

-- testuser / test123
INSERT OR IGNORE INTO users (username, password_hash, is_active)
VALUES ('testuser', 'test123', 1);
