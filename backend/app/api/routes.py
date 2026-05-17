from fastapi import APIRouter
from app.orchestrator.workflow_engine import (
    WorkflowEngine,
    WorkflowTask
)

router = APIRouter()

engine = WorkflowEngine()

@engine.register("icp_discovery")
async def icp_agent(payload):

    company = payload.get("company")

    return {
        "company": company,
        "score": 0.91,
        "status": "qualified"
    }

@router.get("/health")
async def health():

    return {
        "status": "healthy"
    }

@router.post("/workflow")
async def create_workflow(payload: dict):

    task = WorkflowTask(
        workflow_id="demo-workflow",
        agent_type="icp_discovery",
        payload=payload
    )

    await engine.submit(task)

    result = await engine.execute(task)

    return {
        "task_id": task.task_id,
        "result": result
    }
