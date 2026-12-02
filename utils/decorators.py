import time


def track_execution_time(func):

    def wrapper(*args, **kwargs):

        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print(
            f"{func.__name__} "
            f"completed in "
            f"{end-start:.3f}s"
        )  

        return result

    return wrapper
