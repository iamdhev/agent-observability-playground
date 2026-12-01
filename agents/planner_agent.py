from agents.base_agent import BaseAgent


class PlannerAgent(BaseAgent):

    def execute(self, task: str) -> list:

        return [
            f"Analyze request: {task}",
            "Prepare execution plan",
            "Review generated output"
        ]