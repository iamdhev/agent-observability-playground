class AgentLogger:

    def __enter__(self):

        print("Workflow started")

        return self

    def __exit__(self, exc_type, exc_value, traceback):

        print("Workflow Completed")
