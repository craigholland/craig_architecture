def total_count(values):
    total = 0
    for value in values:
        if type(value) is not int:
            raise TypeError("count must be an integer")
        if value < 0:
            raise ValueError("count must be nonnegative")
        total += value
    return total
