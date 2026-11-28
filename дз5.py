class NumberSequenceIterator:

  def __init__(self, start, end):
    self.start = start
    self.end = end

  def __iter__(self):
    """This method acts as a generator, yielding numbers one by one."""
    current = self.start
    while current <= self.end:
      yield current
      current += 1


# Demonstration of usage
if __name__ == "__main__":
  # Create an iterable object instance
  sequence = NumberSequenceIterator(1, 5)

  print("=== Iterating through the generator object ===")
  for number in sequence:
    print(f"Generated number: {number}")

  # You can also iterate multiple times because __iter__ returns a new generator
  print("\n=== Second iteration ===")
  print(list(sequence))