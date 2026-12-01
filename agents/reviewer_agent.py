from agents.base_agent import BaseAgent


class ReviewerAgent(BaseAgent):

    def execute(self, response: str) -> str:

        return f"Review completed: {response}"