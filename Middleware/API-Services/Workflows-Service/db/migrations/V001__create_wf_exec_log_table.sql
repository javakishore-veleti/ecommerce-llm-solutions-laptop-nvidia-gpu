-- V001: Create wf_exec_log table (SQLite)

CREATE TABLE IF NOT EXISTS wf_exec_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    wf_id TEXT NOT NULL,
    wf_engine TEXT NOT NULL DEFAULT 'airflow',
    dataset_category TEXT,
    dataset_sub_category TEXT,
    started_at TEXT NOT NULL DEFAULT (datetime('now')),
    final_status_dt TEXT,
    final_status TEXT,
    status TEXT NOT NULL DEFAULT 'running',
    purpose TEXT,
    input_data_json TEXT,
    runtime_data_json TEXT,
    comments_json TEXT
);

CREATE INDEX IF NOT EXISTS idx_wf_exec_log_wf_id ON wf_exec_log(wf_id);
CREATE INDEX IF NOT EXISTS idx_wf_exec_log_wf_engine ON wf_exec_log(wf_engine);
CREATE INDEX IF NOT EXISTS idx_wf_exec_log_dataset_category ON wf_exec_log(dataset_category);
CREATE INDEX IF NOT EXISTS idx_wf_exec_log_dataset_sub_category ON wf_exec_log(dataset_sub_category);
CREATE INDEX IF NOT EXISTS idx_wf_exec_log_status ON wf_exec_log(status);
CREATE INDEX IF NOT EXISTS idx_wf_exec_log_started_at ON wf_exec_log(started_at);
