import time
import unittest


def measure_time(func):
  """A decorator function that measures the execution time of another function."""

  def wrapper(*args, **kwargs):
    start_time = time.perf_counter()
    result = func(*args, **kwargs)
    end_time = time.perf_counter()
    execution_time = end_time - start_time
    print(
        f"Function '{func.__name__}' executed in {execution_time:.6f} seconds."
    )
    return result

  return wrapper


# Example target function to test
@measure_time
def sample_task(n):
  total = 0
  for i in range(n):
    total += i
  return total


# Unit tests for the timing decorator
class TestMeasureTimeFunction(unittest.TestCase):

  def test_function_returns_correct_value(self):
    @measure_time
    def multiply(a, b):
      return a * b

    result = multiply(4, 5)
    self.assertEqual(result, 20)

  def test_function_execution_takes_time(self):
    @measure_time
    def delayed_task():
      time.sleep(0.05)
      return "completed"

    result = delayed_task()
    self.assertEqual(result, "completed")


if __name__ == "__main__":
  print("=== Running sample demonstration ===")
  sample_task(500000)

  print("\n=== Running unit tests ===")
  unittest.main(argv=[""], exit=False)