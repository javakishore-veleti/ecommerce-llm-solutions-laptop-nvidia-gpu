-- V002: Seed default users (simple passwords for local dev)
-- admin / admin123
INSERT INTO users (username, password_hash, is_active)
VALUES ('admin', 'admin123', TRUE)
ON CONFLICT (username) DO NOTHING;

-- testuser / test123
INSERT INTO users (username, password_hash, is_active)
VALUES ('testuser', 'test123', TRUE)
ON CONFLICT (username) DO NOTHING;
