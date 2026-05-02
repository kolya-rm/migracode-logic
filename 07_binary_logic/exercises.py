"""Binary logic exercises."""
import math


# Exercise 1 — NAND is "universal": every boolean function can be built
# from NAND gates alone. You may ONLY use NAND() in the functions below.
# (No `and`, `or`, `not`, `!=`, `^`, `if`, ternary expressions, etc.)
#
# We give you NAND. Build the rest from it.
def NAND(a: bool, b: bool) -> bool:
    return not (a and b)


# 1a — NOT using one NAND. (Hint: what is NAND(x, x)?)
def NOT(a: bool) -> bool:
    return NAND(a, a)


# 1b — AND using NANDs. (Hint: AND = NOT(NAND).)
def AND(a: bool, b: bool) -> bool:
    return NOT(NAND(a, b))


# 1c — OR using NANDs. (Hint: De Morgan — OR(a,b) = NAND(NOT a, NOT b).)
def OR(a: bool, b: bool) -> bool:
    return NAND(NOT(a), NOT(b))


# 1d — XOR using NANDs. (Classic 4-NAND construction; google/derive it.)
def XOR(a: bool, b: bool) -> bool:
    return NAND(NAND(NAND(a, b), a), NAND(NAND(a,b),b))


# Exercise 2 — apply De Morgan to simplify.
# Rewrite the body of allowed_v1 using De Morgan's law.
# Both functions must have the SAME truth table.
def allowed_v1(is_admin: bool, is_active: bool) -> bool:
    return not (not is_admin or not is_active)


def allowed_v2(is_admin: bool, is_active: bool) -> bool:
    return is_admin and is_active


# Exercise 3 — a real predicate.
# A user can post a comment if:
#   - they are logged in
#   - AND (they are an admin OR their account is older than 7 days)
#   - AND they are NOT banned.
def can_comment(logged_in: bool, is_admin: bool, account_age_days: int, banned: bool) -> bool:
    return logged_in and (is_admin or account_age_days > 7) and not banned


# --- Binary Information Theory exercises ---


# Exercise 4
# Return the minimum number of bits needed to represent `n_options`
# distinct values. (n_options=1 -> 0 bits; 2 -> 1; 3 -> 2; 256 -> 8)
def bits_needed(n_options: int) -> int:
    # TODO (hint: math.ceil(math.log2(n_options)) for n_options > 1)
    return math.ceil(math.log2(n_options))


# Exercise 5
# Return the maximum number of distinct values you can encode in n bits.
def max_values(n_bits: int) -> int:
    # TODO
    return 2 ** n_bits


# Exercise 6 — packing flags into a byte.
# Build an integer where bit i is set if flags[i] is True.
# Bit 0 is the least significant bit.
#   pack_flags([True, False, True])  -> 0b101 == 5
def pack_flags(flags: list[bool]) -> int:
    # TODO
    result = 0
    for i in range(len(flags)):
        if (flags[i]):
            result = result + 2 ** i
    return result

# Exercise 7 — unpack the i-th flag from an integer byte.
def get_flag(byte: int, i: int) -> bool:
    # TODO
    return bin(byte)[len(bin(byte)) - 1 - i] == "1"


# Exercise 8 — Shannon information.
# Return -log2(p) in bits. Assume 0 < p <= 1.
def information_bits(p: float) -> float:
    # TODO
    return -math.log2(p)


# Exercise 9 — yes/no questions to find a value.
# You're playing 20 questions to find ONE value out of n equally-likely
# possibilities. Return the worst-case number of yes/no questions needed,
# assuming optimal bisection.
def questions_needed(n: int) -> int:
    # TODO
    return math.ceil(math.log2(n))


if __name__ == "__main__":
    from itertools import product
    from math import isclose
    # Exercise 1 — gates built from NAND match canonical truth tables.
    not_table = {False: True, True: False}
    and_table = {(False, False): False, (False, True): False,
                 (True, False): False,  (True, True): True}
    or_table  = {(False, False): False, (False, True): True,
                 (True, False): True,   (True, True): True}
    xor_table = {(False, False): False, (False, True): True,
                 (True, False): True,   (True, True): False}

    for a in [False, True]:
        assert NOT(a) == not_table[a]
    for a, b in product([False, True], repeat=2):
        assert AND(a, b) == and_table[(a, b)]
        assert OR(a, b)  == or_table[(a, b)]
        assert XOR(a, b) == xor_table[(a, b)]
        assert allowed_v1(a, b) == allowed_v2(a, b)

    assert can_comment(True, False, 30, False) is True
    assert can_comment(True, True, 0, False) is True       # admin overrides age
    assert can_comment(True, False, 1, False) is False     # too new, not admin
    assert can_comment(False, True, 999, False) is False   # not logged in
    assert can_comment(True, True, 999, True) is False     # banned

    # Information theory
    assert bits_needed(1) == 0
    assert bits_needed(2) == 1
    assert bits_needed(3) == 2
    assert bits_needed(256) == 8
    assert bits_needed(1000) == 10

    assert max_values(0) == 1
    assert max_values(1) == 2
    assert max_values(8) == 256

    assert pack_flags([True, False, True]) == 0b101
    assert pack_flags([False, False, False, True]) == 0b1000
    assert pack_flags([]) == 0

    byte = 0b10100110
    assert get_flag(byte, 0) is False
    assert get_flag(byte, 1) is True
    assert get_flag(byte, 2) is True
    assert get_flag(byte, 7) is True

    assert isclose(information_bits(0.5), 1.0)
    assert isclose(information_bits(0.25), 2.0)
    assert isclose(information_bits(1.0), 0.0)

    assert questions_needed(1) == 0
    assert questions_needed(2) == 1
    assert questions_needed(100) == 7
    assert questions_needed(1_000_000) == 20

    print("All exercises passed!")
