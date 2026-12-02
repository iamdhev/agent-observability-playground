from agents.base_agent import BaseAgent
from utils.decorators import track_execution_time


class PlannerAgent(BaseAgent):

    @track_execution_time
    def execute(self, task: str) -> list:

        return [
            f"Analyze request: {task}",
            "Prepare execution plan",
            "Review generated output"
        ]