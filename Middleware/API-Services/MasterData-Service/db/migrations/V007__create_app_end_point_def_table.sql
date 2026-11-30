-- V007: Create app_end_point_def table (SQLite)

CREATE TABLE IF NOT EXISTS app_end_point_def (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    end_point_type VARCHAR(100) NOT NULL,
    source_location VARCHAR(500),
    destination_location VARCHAR(500),
    category VARCHAR(255),
    sub_category VARCHAR(255),
    primary_tag VARCHAR(255),
    secondary_tag VARCHAR(255),
    third_tag VARCHAR(255),
    other_tags_json_list TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
