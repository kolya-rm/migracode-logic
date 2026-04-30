# Falsification

> Testing a theory by **trying to prove it wrong**.

Coined by philosopher Karl Popper. A theory is only valuable if it *could* be
shown false. The more attempts to break it that fail, the more we trust it —
but it is *never* proven, only "not yet broken".

## Classic example

Theory: "All swans are white."

- Confirming swans is useless: a million white swans don't prove the theory.
- **One** black swan disproves it forever.

So we should hunt for black swans, not collect white ones.

## Why it matters in programming

This is exactly how you should write tests:

- ❌ *Bad mindset:* "Let me write tests that pass so I feel good."
- ✅ *Good mindset:* "Let me write tests that try to break my code."

Edge cases, boundary values, weird inputs, empty lists, negative numbers, unicode,
huge inputs — all are attempts to **falsify** the claim "my function works".

## Induction → falsification

Induction makes general guesses. Falsification stress-tests them. The pair is
how science (and good engineering) actually works:

```
  observe examples → induce a rule → try to falsify it → if it survives, keep using it
                                  ↘  if broken, revise or replace the rule
```

## In Python

```python
def is_palindrome(s: str) -> bool:
    return s == s[::-1]

# Confirming tests (weak)
assert is_palindrome("aba")
assert is_palindrome("abba")

# Falsifying tests (strong — they try to break it)
assert is_palindrome("") is True               # empty edge case
assert is_palindrome("Aba") is False           # case sensitivity
assert is_palindrome("a b a") is True          # spaces preserved?
assert is_palindrome("résumé"[::-1]) is False  # unicode
```

If a falsifying test fails, you have either:
1. found a real bug, or
2. discovered the spec was unclear — you must decide what is correct.

## Exercises

See `exercises.py`. You will be given functions and asked to write
**falsifying** test cases that break them.
