# Problem Domain

> Identifying the **bounded space** that contains all possible solutions to a problem.

Before you solve a problem, ask: *what are all the things the answer could be?*
That set is the **problem domain** (or "search space").

## Classic example

"Guess a number between 1 and 100."

The problem domain is exactly the integers `{1, 2, 3, ..., 100}` — 100 candidates.
The answer **must** be in there. Anything outside is impossible.

## Why it matters in programming

Defining the domain tells you:

- **What is impossible** (so you don't waste time searching there).
- **How big the problem is** (10 candidates? a million? infinite?).
- **What strategy might work** (small domain → try them all; huge domain → need a smarter method).

Examples:

| Problem                            | Problem domain                              |
|------------------------------------|---------------------------------------------|
| Find a 4-digit PIN                 | 10,000 strings (`0000`–`9999`)              |
| Sort a list of N items             | N! possible orderings (only 1 is correct)   |
| Find a word in a dictionary        | All words in the dictionary                 |
| Find a bug in 50 commits           | Those 50 commits                            |
| Decide if user input is a valid email | All possible strings (infinite!)         |

## In Python

```python
# PIN cracking: the domain is small enough to brute-force.
def crack_pin(check) -> str | None:
    for n in range(10_000):
        candidate = f"{n:04d}"
        if check(candidate):
            return candidate
    return None
```

## Reducing the domain

A huge part of problem solving is **shrinking** the domain:

- "Find a number 1–100" → 100 candidates.
- "...and it's even" → 50 candidates.
- "...and it's > 50" → 25 candidates.
- "...and it's prime" → a handful.

Every constraint cuts the domain. The next topic — **bisection** — is a powerful
tool for cutting the domain in half each step.

## Exercises

See `exercises.py`. You will compute the size of various problem domains and
generate them.
