from workflow.workflow import Workflow
from utils.agent_logger import AgentLogger


if __name__ == "__main__":

    try:
        workflow = Workflow()

        with AgentLogger():
            workflow.run("Create API documentation")

    except AgentExecutionError as ex:
        print(f"Workflow failed: {ex}")

    finally:
        print("Program completed")