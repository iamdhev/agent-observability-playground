from agents.planner_agent import PlannerAgent
from agents.executor_agent import ExecutorAgent 
from agents.reviewer_agent import ReviewerAgent

class Workflow:

    def run(self, query: str):

        planner = PlannerAgent()
        executor = ExecutorAgent()
        reviewer = ReviewerAgent()

        plan = planner.execute(query)

        print("PLAN")
        print(plan)

        result = executor.execute(query)

        print("EXECUTION")
        print(result)

        final = reviewer.execute(result)

        print("REVIEW")

        print(final)