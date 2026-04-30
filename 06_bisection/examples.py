"""Bisection: halve the problem space at each step."""


def guess_number(secret: int, lo: int = 1, hi: int = 100) -> int:
    """Find `secret` by bisection. Returns the number of guesses used."""
    guesses = 0
    while lo <= hi:
        guesses += 1
        mid = (lo + hi) // 2
        if mid == secret:
            return guesses
        if mid < secret:
            lo = mid + 1
        else:
            hi = mid - 1
    return guesses  # not found (shouldn't happen if secret is in range)


def binary_search(sorted_list: list[int], target: int) -> int | None:
    lo, hi = 0, len(sorted_list) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


if __name__ == "__main__":
    # 7 guesses suffice for 1..100; 20 for 1..1_000_000
    print("Guesses to find 73 in 1..100:", guess_number(73))
    print("Guesses to find 999_999 in 1..1_000_000:",
          guess_number(999_999, 1, 1_000_000))

    data = [1, 4, 7, 10, 14, 22, 31, 47, 60, 89]
    print("Index of 47:", binary_search(data, 47))
    print("Index of 5: ", binary_search(data, 5))
