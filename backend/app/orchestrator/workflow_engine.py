from enum import Enum
from dataclasses import dataclass, field
from typing import Dict
from datetime import datetime
import uuid
import json

from app.core.database import db
from app.core.audit import audit
from app.core.policy import policy

class TaskState(Enum):
    PENDING = "pending"
    RUNNING = "running"
    BLOCKED = "blocked"
    COMPLETED = "completed"
    FAILED = "failed"

@dataclass
class WorkflowTask:
    task_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    workflow_id: str = ""
    agent_type: str = ""
    payload: Dict = field(default_factory=dict)
    state: TaskState = TaskState.PENDING
    retries: int = 0
    created_at: datetime = field(default_factory=datetime.utcnow)

class WorkflowEngine:

    def __init__(self):
        self.handlers = {}

    def register(self, agent_type: str):

        def decorator(fn):
            self.handlers[agent_type] = fn
            return fn

        return decorator

    async def submit(self, task: WorkflowTask):

        await db.execute(
            """
            INSERT INTO workflow_tasks (
                task_id,
                workflow_id,
                agent_type,
                payload,
                state,
                retries
            )
            VALUES ($1, $2, $3, $4, $5, $6)
            """,
            task.task_id,
            task.workflow_id,
            task.agent_type,
            json.dumps(task.payload),
            task.state.value,
            task.retries
        )

        await audit.log(
            task.task_id,
            "TASK_SUBMITTED",
            task.payload
        )

        return task.task_id

    async def execute(self, task: WorkflowTask):

        handler = self.handlers.get(task.agent_type)

        if not handler:
            raise ValueError(f"No handler for {task.agent_type}")

        validation = policy.validate(
            task.agent_type,
            task.payload
        )

        if not validation["allowed"]:

            task.state = TaskState.BLOCKED

            await audit.log(
                task.task_id,
                "TASK_BLOCKED",
                validation
            )

            return {
                "status": "blocked",
                "reason": validation["reason"]
            }

        task.state = TaskState.RUNNING

        await audit.log(
            task.task_id,
            "TASK_STARTED",
            {
                "agent_type": task.agent_type
            }
        )

        result = await handler(task.payload)

        task.state = TaskState.COMPLETED

        await db.execute(
            """
            UPDATE workflow_tasks
            SET state = $1
            WHERE task_id = $2
            """,
            task.state.value,
            task.task_id
        )

        await audit.log(
            task.task_id,
            "TASK_COMPLETED",
            result
        )

        return result
