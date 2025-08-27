import json
from typing import Dict

# Import agents (stubs for now)
from backend.routers import research, draft, strategy, trial, intake

class Orchestrator:
    def __init__(self):
        self.agents = {
            "intake": intake,
            "research": research,
            "draft": draft,
            "strategy": strategy,
            "trial": trial
        }

    def run(self, task: str, payload: Dict):
        if task not in self.agents:
            return {"error": "Unknown task"}
        agent = self.agents[task]
        # Call the right agent’s route function
        if task == "research":
            return agent.run_research(payload.get("query", ""))
        elif task == "draft":
            return agent.draft_petition(payload)
        elif task == "strategy":
            return agent.strategy(payload.get("query", ""))
        elif task == "trial":
            return agent.cross_exam(payload.get("prep_text", ""))
        elif task == "intake":
            return payload
        return {"status": "error", "message": "No handler"}

if __name__ == "__main__":
    orch = Orchestrator()
    print(json.dumps(orch.run("research", {"query": "Florida timesharing"}), indent=2))
