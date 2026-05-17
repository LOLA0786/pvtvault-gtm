CREATE TABLE IF NOT EXISTS workflow_tasks (
    task_id UUID PRIMARY KEY,
    workflow_id TEXT,
    agent_type TEXT,
    payload JSONB,
    state TEXT,
    retries INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT NOW()
);
