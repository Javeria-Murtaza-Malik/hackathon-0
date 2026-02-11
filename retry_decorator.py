import time
import logging
from functools import wraps

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TransientError(Exception):
    """Custom exception for transient errors that should be retried"""
    pass


def retry_with_backoff(max_attempts=3, base_delay=1, max_delay=60):
    """
    Decorator that adds retry logic with exponential backoff for transient errors.
    
    Args:
        max_attempts: Maximum number of attempts (default: 3)
        base_delay: Initial delay between retries in seconds (default: 1)
        max_delay: Maximum delay between retries in seconds (default: 60)
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except TransientError as e:
                    if attempt == max_attempts - 1:
                        logger.error(f'Final attempt failed after {max_attempts} attempts: {str(e)}')
                        raise
                    delay = min(base_delay * (2 ** attempt), max_delay)
                    logger.warning(f'Attempt {attempt+1} failed: {str(e)}, retrying in {delay}s')
                    time.sleep(delay)
            return None  # This line should never be reached due to the exception handling above
        return wrapper
    return decorator


# Example usage of the decorator
@retry_with_backoff(max_attempts=3, base_delay=1, max_delay=10)
def example_api_call():
    """
    Example function that might fail temporarily.
    This simulates an API call that could experience transient failures.
    """
    import random
    
    # Simulate a random failure
    if random.random() < 0.7:  # 70% chance of failure for demonstration
        raise TransientError("Simulated API timeout")
    
    return "Success!"


if __name__ == "__main__":
    # Example of using the retry mechanism
    try:
        result = example_api_call()
        print(f"API call succeeded: {result}")
    except Exception as e:
        print(f"All attempts failed: {str(e)}")