class PolicyEngine:

    def validate(
        self,
        agent_type: str,
        payload: dict
    ):

        banned_companies = [
            "CompetitorAI",
            "MaliciousCorp"
        ]

        company = payload.get("company")

        if company in banned_companies:

            return {
                "allowed": False,
                "reason": "Company blocked by policy"
            }

        return {
            "allowed": True
        }

policy = PolicyEngine()
