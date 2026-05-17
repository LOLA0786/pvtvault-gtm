import uuid
import json

from app.core.database import db

class AuditLogger:

    async def log(
        self,
        task_id: str,
        event_type: str,
        payload: dict
    ):

        await db.execute(
            """
            INSERT INTO audit_events (
                event_id,
                task_id,
                event_type,
                payload
            )
            VALUES ($1, $2, $3, $4)
            """,
            str(uuid.uuid4()),
            task_id,
            event_type,
            json.dumps(payload)
        )

audit = AuditLogger()
