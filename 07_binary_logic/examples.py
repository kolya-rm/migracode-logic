"""Binary logic: AND, OR, NOT and friends."""

from itertools import product


def truth_table(expression, var_names: list[str]) -> None:
    """Print the truth table for a boolean function of N variables."""
    header = " | ".join(var_names) + " || result"
    print(header)
    print("-" * len(header))
    for values in product([False, True], repeat=len(var_names)):
        kwargs = dict(zip(var_names, values))
        result = expression(**kwargs)
        cells = [str(v)[0] for v in values]
        print(" | ".join(cells) + " || " + str(result)[0])


def xor(a: bool, b: bool) -> bool:
    """Exclusive OR — true if exactly one of a, b is true."""
    return (a or b) and not (a and b)


def implies(a: bool, b: bool) -> bool:
    """Logical implication: 'if a then b'. False only when a is True and b is False."""
    return (not a) or b


def bits_needed(n_options: int) -> int:
    """Minimum bits to distinguish n_options distinct values."""
    from math import ceil, log2
    if n_options <= 1:
        return 0
    return ceil(log2(n_options))


def shannon_information(probability: float) -> float:
    """Information content (in bits) of an event with given probability."""
    from math import log2
    return -log2(probability)


if __name__ == "__main__":
    print("AND:")
    truth_table(lambda a, b: a and b, ["a", "b"])
    print("\nXOR:")
    truth_table(xor, ["a", "b"])
    print("\nIMPLIES:")
    truth_table(implies, ["a", "b"])

    # De Morgan check:
    for a, b in product([False, True], repeat=2):
        assert (not (a and b)) == ((not a) or (not b))
        assert (not (a or b)) == ((not a) and (not b))
    print("\nDe Morgan's laws verified.")

    print("\n--- Binary Information Theory ---")
    for n in [2, 4, 7, 100, 256, 1_000_000]:
        print(f"{n:>8} options -> {bits_needed(n)} bits")

    print("\nInformation content:")
    print(f"  fair coin (p=0.5):     {shannon_information(0.5):.2f} bits")
    print(f"  6-sided die (p=1/6):   {shannon_information(1/6):.2f} bits")
    print(f"  rare event (p=0.01):   {shannon_information(0.01):.2f} bits")
    print(f"  near-certain (p=0.99): {shannon_information(0.99):.2f} bits")

    # Packing 8 flags into a single byte
    LOGGED_IN = 1 << 0
    IS_ADMIN  = 1 << 2
    DARK_MODE = 1 << 5
    user_flags = 0
    user_flags |= LOGGED_IN
    user_flags |= IS_ADMIN
    print(f"\nUser flags byte: {user_flags:08b}")
    print(f"  is admin?  {bool(user_flags & IS_ADMIN)}")
    print(f"  dark mode? {bool(user_flags & DARK_MODE)}")
