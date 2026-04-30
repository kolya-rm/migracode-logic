"""Falsification: try to break the theory."""


def average(numbers: list[float]) -> float:
    """Theory: returns the average of the numbers."""
    return sum(numbers) / len(numbers)


def try_to_falsify_average() -> None:
    """We try to break the average() theory."""
    # Easy confirming cases
    assert average([1, 2, 3]) == 2

    # Now: hunt for black swans.
    try:
        average([])  # falsifier: empty list
    except ZeroDivisionError:
        print("Falsified! average([]) raises ZeroDivisionError — spec is incomplete.")

    # Floating point is sneaky too:
    result = average([0.1, 0.2])
    if result != 0.15:
        print(f"Falsified! average([0.1, 0.2]) = {result}, not exactly 0.15.")


if __name__ == "__main__":
    try_to_falsify_average()
