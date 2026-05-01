"""Bisection exercises."""
import math
from typing import Optional

# Exercise 1
# Implement classic binary search on a sorted list.
# Return the index of `target`, or -1 if not found.
def binary_search(sorted_list: list[int], target: int) -> Optional[int]:
    lo, hi = 0, len(sorted_list) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# Exercise 2
# How many bisection steps are needed in the WORST case to find a number
# in a range of size n? (Hint: ceil(log2(n)).)
def worst_case_steps(n: int) -> int:
    return math.ceil(math.log2(n))


# Exercise 3 — bug bisection.
# `releases` is a list of release names in chronological order. The function
# `is_broken(name)` returns True if that release contains the bug. The bug
# was introduced at some point and persists from then on.
# Find the FIRST broken release using bisection, with O(log n) calls.
def first_broken_release(releases: list[str], is_broken) -> Optional[str]:
    lo, hi = 0, len(releases) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if not is_broken(releases[mid]) and is_broken(releases[mid + 1]):
            return releases[mid + 1]
        if (is_broken(releases[mid])):
            hi = mid - 1
        else:
            lo = mid + 1
    return None


if __name__ == "__main__":
    data = [1, 3, 5, 7, 9, 11, 13]
    assert binary_search(data, 7) == 3
    assert binary_search(data, 1) == 0
    assert binary_search(data, 13) == 6
    assert binary_search(data, 4) == -1
    assert binary_search([], 1) == -1

    assert worst_case_steps(1) == 0 or worst_case_steps(1) == 1  # accept either convention
    assert worst_case_steps(100) == 7
    assert worst_case_steps(1_000_000) == 20

    releases = ["v1.0", "v1.1", "v1.2", "v1.3", "v1.4", "v1.5", "v1.6"]
    # Bug introduced in v1.4 — calls counted to ensure log behaviour.
    calls = {"n": 0}
    def is_broken(name: str) -> bool:
        calls["n"] += 1
        return name >= "v1.4"
    assert first_broken_release(releases, is_broken) == "v1.4"
    assert calls["n"] <= 4, f"Used {calls['n']} calls — should be log2(7) ≈ 3"
    print("All exercises passed!")
