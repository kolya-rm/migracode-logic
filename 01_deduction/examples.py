"""Deduction: from general rules to certain conclusions."""


# Rule: an integer is even if it is divisible by 2.
def is_even(n: int) -> bool:
    return n % 2 == 0


# Rule: a year is a leap year if divisible by 4, except centuries
# unless they are divisible by 400.
def is_leap_year(year: int) -> bool:
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0


# Rule: a triangle is valid if the sum of any two sides
# is greater than the third side.
def is_valid_triangle(a: float, b: float, c: float) -> bool:
    return a + b > c and a + c > b and b + c > a


if __name__ == "__main__":
    # Given the rule, these conclusions are GUARANTEED.
    print("Is 10 even?", is_even(10))           # True
    print("Is 2000 a leap year?", is_leap_year(2000))  # True
    print("Is 1900 a leap year?", is_leap_year(1900))  # False
    print("Triangle (3,4,5)?", is_valid_triangle(3, 4, 5))  # True
    print("Triangle (1,2,5)?", is_valid_triangle(1, 2, 5))  # False
