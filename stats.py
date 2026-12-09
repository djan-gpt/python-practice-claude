def average(numbers: list[float]) -> float:
    if len(numbers) == 0:
        raise ValueError("Cannot compute average of an empty list")
    else:
        return sum(numbers) / len(numbers)
    """Return the arithmetic mean. Raise ValueError for an empty list."""