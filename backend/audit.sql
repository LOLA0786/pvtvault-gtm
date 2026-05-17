CREATE TABLE IF NOT EXISTS audit_events (
    event_id UUID PRIMARY KEY,
    task_id UUID,
    event_type TEXT,
    payload JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);
