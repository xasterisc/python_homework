import logging
import functools

logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log"))
logger.addHandler(logging.StreamHandler())


def logger_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)
            logger.info(
                f"function: {func.__name__} | positional: {args} | "
                f"keyword: {kwargs} | return: {result}"
            )
            return result
        except Exception as e:
            logger.error(f"function: {func.__name__} | FAILED with error: {e}")
            raise

    return wrapper


@logger_decorator
def say_hello():
    print("Hello World!")


@logger_decorator
def check_arguments(*args):
    return True


@logger_decorator
def return_the_decorator(**kwargs):
    return logger_decorator


print("\n--- Call say_hello ---")
say_hello()

print("\n--- Call check_decorator ---")
print(check_arguments(1, "Apple", 3.14, True))

print("\n--- Use return_the_decorator ---")
result = return_the_decorator(user="Admin", status="Active")
print(f"Returned object: {result}")
