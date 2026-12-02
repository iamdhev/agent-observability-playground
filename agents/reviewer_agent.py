from agents.base_agent import BaseAgent
from utils.decorators import track_execution_time


class ReviewerAgent(BaseAgent):

    @track_execution_time
    def execute(self, response: str) -> str:

        return f"Review completed: {response}"