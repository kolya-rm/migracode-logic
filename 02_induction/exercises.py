"""Induction exercises.

You will be given examples. Infer the rule, then implement it.
Afterwards, try to find a counter-example that would break your guess.
"""


# Exercise 1
# Examples:
#   f(1) -> 1
#   f(2) -> 4
#   f(3) -> 9
#   f(4) -> 16
# Induce the rule and implement it.
def f(n: int) -> int:
    return n ** 2


# Exercise 2
# Examples (input -> output):
#   "hello"   -> "Hello"
#   "world"   -> "World"
#   "python"  -> "Python"
# Induce a rule for transforming strings.
def transform(s: str) -> str:
    s[0].capitalize()
    return s


# Exercise 3 — the danger of induction.
# Look at these examples and write what you THINK the rule is in a comment,
# then implement guess(). Run the file and see if your guess survives the
# hidden test cases at the bottom.
#
# Examples:
#   guess([2, 4, 6]) -> True
#   guess([1, 3, 5]) -> False
#   guess([10, 20])  -> True
#   guess([7])       -> False
#
# Your hypothesis (write it here): ______________________________
def guess(numbers: list[int]) -> bool:
    return not sum(numbers) % 2


if __name__ == "__main__":
    assert f(5) == 25
    assert f(10) == 100
    assert transform("hello") == "Hello"
    assert transform("ada") == "Ada"

    # Counter-example tests for guess(). If your induction was too narrow,
    # one of these will fail. That is induction's weakness — and the
    # bridge to the next topic, Falsification.
    assert guess([2, 4, 6]) is True
    assert guess([1, 3, 5]) is False
    assert guess([0]) is True       # 0 is even
    assert guess([2, 3]) is False   # mixed -> not all even

    print("All exercises passed!")
