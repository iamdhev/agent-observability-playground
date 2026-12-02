from agents.base_agent import BaseAgent
from utils.decorators import track_execution_time
from exceptions import AgentExecutionError


class ExecutorAgent(BaseAgent):

    @track_execution_time
    def execute(self, task: str) -> list:
        return f"Executing: {task}"