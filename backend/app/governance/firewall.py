from pydantic import BaseModel
from typing import Literal
from dataclasses import dataclass

class ExecutionIntent(BaseModel):
    agent_id: str
    action_type: str
    target_contact_id: str
    payload: dict
    confidence: float

@dataclass
class GovernanceDecision:
    outcome: Literal["ALLOW", "REVIEW", "BLOCK"]
    reason: str
    risk_score: float

class DecisionFirewall:
    CONFIDENCE_THRESHOLD = 0.65

    async def evaluate(
        self,
        intent: ExecutionIntent
    ) -> GovernanceDecision:

        if intent.confidence < self.CONFIDENCE_THRESHOLD:
            return GovernanceDecision(
                outcome="BLOCK",
                reason="confidence too low",
                risk_score=0.9
            )

        return GovernanceDecision(
            outcome="ALLOW",
            reason="passed",
            risk_score=0.1
        )
