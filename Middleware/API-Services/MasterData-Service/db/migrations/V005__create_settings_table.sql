-- V005: Create settings table (SQLite)

CREATE TABLE IF NOT EXISTS settings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    purpose TEXT NOT NULL,
    source TEXT,
    target TEXT,
    optional_fields TEXT,
    status TEXT NOT NULL DEFAULT 'pending',
    latest_status TEXT,
    latest_status_dt TEXT,
    first_status_dt TEXT NOT NULL DEFAULT (datetime('now')),
    created_on TEXT NOT NULL DEFAULT (datetime('now')),
    updated_on TEXT NOT NULL DEFAULT (datetime('now')),
    created_by TEXT,
    updated_by TEXT
);

CREATE INDEX IF NOT EXISTS idx_settings_purpose ON settings(purpose);
CREATE INDEX IF NOT EXISTS idx_settings_status ON settings(status);
CREATE INDEX IF NOT EXISTS idx_settings_created_on ON settings(created_on);
