# Bisection

> Reasoning by **halving the problem space** until it is the smallest possible size.

Each step throws away half of the candidates. After `k` steps, a domain of size `N`
shrinks to `N / 2^k`. That is shockingly fast: a million candidates take only
**20 steps**.

## Classic example: the guessing game

> "I'm thinking of a number between 1 and 100."

- Guess 50. "Higher." → domain is now 51..100 (50 candidates).
- Guess 75. "Lower." → 51..74 (24).
- Guess 62. "Higher." → 63..74 (12).
- ...continue halving... ~7 guesses suffice.

Compare to guessing one at a time: 50 guesses on average. Bisection is
**exponentially faster** — but it requires:

1. **An ordered domain.** You must be able to say "higher / lower".
2. **A reliable test** at each step.

## Why it matters in programming

- **Binary search:** find an item in a sorted array in `O(log N)`.
- **Debugging:** "When did this break?" Use `git bisect` to find the bad commit.
- **Numerical methods:** find a root of `f(x) = 0` by halving an interval.
- **Narrowing a bug:** comment out half the code, see if the bug remains.

## In Python

```python
def binary_search(sorted_list: list[int], target: int) -> int | None:
    lo, hi = 0, len(sorted_list) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            lo = mid + 1   # throw away the lower half
        else:
            hi = mid - 1   # throw away the upper half
    return None
```

After 30 steps you can search through a billion items.

## Bisecting a bug

```
v1.0  v1.1  v1.2  v1.3  v1.4  v1.5  v1.6  v1.7  v1.8  v1.9
 OK    OK    OK    OK    OK    ??    ??    ??    BUG   BUG
                                    test v1.7 — if BUG, bug entered ≤ v1.7
                                    if OK, bug entered between v1.7 and v1.8
```

This is what `git bisect` automates.

## Exercises

See `exercises.py`. You will implement classic bisection (binary search)
and use it to debug a list of releases.
