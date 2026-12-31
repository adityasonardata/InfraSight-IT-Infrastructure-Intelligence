-- Optional PostgreSQL schema for the processed mart
CREATE TABLE IF NOT EXISTS incident_mart (
 incident_id TEXT PRIMARY KEY, ci_id TEXT NOT NULL,
 opened_at TIMESTAMP, resolved_at TIMESTAMP,
 priority TEXT, category TEXT, resolution_hours NUMERIC,
 sla_target_hours NUMERIC, sla_breached BOOLEAN,
 region TEXT, environment TEXT, service TEXT, change_id TEXT
);
