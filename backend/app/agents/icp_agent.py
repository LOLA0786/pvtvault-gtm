from app.orchestrator.workflow_engine import WorkflowEngine

engine = WorkflowEngine()

@engine.register("icp_discovery")
async def run(payload):

    company = payload.get("company")

    return {
        "company": company,
        "score": 0.91,
        "status": "qualified"
    }
