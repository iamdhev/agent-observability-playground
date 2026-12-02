from agents.planner_agent import PlannerAgent
from agents.executor_agent import ExecutorAgent 
from agents.reviewer_agent import ReviewerAgent
from utils.logger import log

class Workflow:

    def run(self, query: str):

        planner = PlannerAgent()
        executor = ExecutorAgent()
        reviewer = ReviewerAgent()


        log("Planner started ")
        
        plan = planner.execute(query)

        print("PLAN")
        print(plan)

        log("Planner completed")
        
        result = executor.execute(query)

        print("EXECUTION")
        print(result)

        final = reviewer.execute(result)

        print("REVIEW")

        print(final)