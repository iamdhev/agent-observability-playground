from agents.base_agent import BaseAgent


class ExecutorAgent(BaseAgent):

    def execute(self, task: str) -> list:

        return f"Executing: {task}"