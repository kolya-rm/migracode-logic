import re

"""Deduction exercises.

For each TODO, apply the stated rule(s) and return the deduced result.
"""


# Exercise 1
# Rule: a password is "strong" if it has at least 8 characters
# AND contains at least one digit.
def is_strong_password(password: str) -> bool:
    if re.search("[0-9]", password):
        return len(password) >= 8
    return False


# Exercise 2
# Rules:
#   - A student passes if their average grade is >= 5.
#   - A student gets honors if they pass AND average >= 9.
# Return one of: "fail", "pass", "honors".
def grade_outcome(grades: list[float]) -> str:
    average = sum(grades) / len(grades)
    if average >= 9:
        return "honors"
    elif average >= 5:
        return "pass"
    else:
        return "fail"


# Exercise 3 — find the broken premise.
# The function below claims to deduce whether someone can drive.
# At least one premise is wrong. Read it, find the bug, fix it,
# and write a one-line comment explaining what was wrong.
def can_drive(age: int, has_license: bool) -> bool:
    # Rule: a person can drive if they have a license OR they are 16+.
    return has_license and age >= 16


# Exercise 4
# Rule: FizzBuzz — given n, return:
#   "FizzBuzz" if divisible by 3 AND 5
#   "Fizz"     if divisible by 3
#   "Buzz"     if divisible by 5
#   str(n)     otherwise
def fizzbuzz(n: int) -> str:
    if not n % 3 and not n % 5:
        return "FizzBuzz"
    elif not n % 3:
        return "Fizz"
    elif not n % 5:
        return "Buzz"
    return str(n)


if __name__ == "__main__":
    # Quick self-check
    assert is_strong_password("abcdef12") is True
    assert is_strong_password("short1") is False
    assert grade_outcome([9, 10, 9]) == "honors"
    assert grade_outcome([5, 6, 4]) == "pass"
    assert grade_outcome([2, 3, 1]) == "fail"
    assert fizzbuzz(15) == "FizzBuzz"
    assert fizzbuzz(9) == "Fizz"
    assert fizzbuzz(10) == "Buzz"
    assert fizzbuzz(7) == "7"
    print("All exercises passed!")
