CREATE TABLE IF NOT EXISTS airflow_sync_history (
    id SERIAL PRIMARY KEY,
    synced_count INT NOT NULL DEFAULT 0,
    failed_count INT NOT NULL DEFAULT 0,
    synced_at TIMESTAMP NOT NULL DEFAULT NOW()
);
