"""Problem domain exercises."""

from math import factorial


# Exercise 1
# Return the size of the problem domain for "all integers from a to b inclusive".
def domain_size_range(a: int, b: int) -> int:
    return b - a + 1


# Exercise 2
# Return the size of the domain for "all possible orderings of n distinct items".
# (Hint: this is n!)
def domain_size_orderings(n: int) -> int:
    return factorial(n)


# Exercise 3
# Return the size of the domain for "all passwords of length L using
# an alphabet of size A".
def domain_size_passwords(alphabet_size: int, length: int) -> int:
    return alphabet_size ** length


# Exercise 4
# A 3-character "code" uses uppercase letters AND digits.
# How many possible codes are there?
def number_of_codes() -> int:
    return domain_size_passwords(26 + 10, 3)


# Exercise 5 — reducing the domain
# Original problem: find a number 1..1000.
# After constraint A: it is even.       -> domain size?
# After constraint B: it is also > 500. -> domain size?
# After constraint C: it ends in 0.     -> domain size?
def reduced_domain_sizes() -> tuple[int, int, int]:
    # Return (after_A, after_B, after_C)
    # TODO
    pass


if __name__ == "__main__":
    assert domain_size_range(1, 100) == 100
    assert domain_size_range(5, 5) == 1
    assert domain_size_orderings(5) == factorial(5)
    assert domain_size_passwords(2, 8) == 256
    assert number_of_codes() == 36 ** 3  # 26 letters + 10 digits, length 3
    a, b, c = reduced_domain_sizes()
    assert a == 500
    assert b == 250
    assert c == 50
    print("All exercises passed!")
