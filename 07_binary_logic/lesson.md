# Binary Logic

> Reasoning with only **two possible states**: true or false.

Every digital computer ultimately runs on this. Every condition in your code is
ultimately reduced to one bit: take the branch, or don't.

## The three core operators

| Operator | Python | Truth                                                        |
|----------|--------|--------------------------------------------------------------|
| AND      | `and`  | True only if **both** sides are true                         |
| OR       | `or`   | True if **at least one** side is true                        |
| NOT      | `not`  | Flips true ↔ false                                           |

### Truth tables

```
A   B   A and B   A or B   not A
F   F     F         F        T
F   T     F         T        T
T   F     F         T        F
T   T     T         T        F
```

## Why it matters in programming

- Every `if`, `while`, filter, validation, permission check.
- Database `WHERE` clauses.
- Search filters: "free shipping AND under €50 AND (red OR blue)".
- Hardware: AND/OR/NOT gates physically built from transistors.

## De Morgan's laws (extremely useful for refactoring)

```
not (A and B)  ==  (not A) or (not B)
not (A or B)   ==  (not A) and (not B)
```

Example refactor:

```python
# Confusing:
if not (user.is_admin and user.is_active):
    deny()

# Clearer (De Morgan):
if (not user.is_admin) or (not user.is_active):
    deny()
```

## Short-circuit evaluation in Python

`and` / `or` stop as soon as the answer is known:

```python
if user is not None and user.is_active:   # safe — short-circuits
    ...
```

If `user is None`, Python never evaluates `user.is_active` (which would crash).

## Common pitfalls

- `if x == True` — never write this. Just `if x`.
- `==` vs `is` — `is` checks identity, not value.
- Truthiness: empty containers, `0`, `""`, `None` are all falsy in Python.

## Binary Information Theory

A single true/false answer is one **bit** of information. Bits are the smallest
unit of information — one yes-or-no question answered.

### Counting bits

With `n` bits you can represent `2^n` distinct things:

| Bits | Combinations | Example                              |
|------|--------------|--------------------------------------|
| 1    | 2            | on / off                             |
| 2    | 4            | N / S / E / W                        |
| 3    | 8            | days of the week (with one spare)    |
| 4    | 16           | a hex digit                          |
| 8    | 256          | a byte — one ASCII character         |
| 16   | 65,536       | a small integer / unicode plane      |
| 32   | ~4.3 billion | an IPv4 address, a 32-bit int        |

Going the other way: to represent `N` distinct things you need
`ceil(log2(N))` bits.

### Bits as questions answered

Each bit cuts the space of possibilities **in half** (this is exactly bisection
from topic 06!). Guessing a number from 1 to 100:

- 1 bit answered → 50 candidates left
- 2 bits → 25
- ...
- 7 bits → 1 candidate

So `log2(100) ≈ 6.64` → you need 7 yes/no questions in the worst case.

### Information ≠ data size

A 1 GB file of all zeros carries almost **no** information — it's predictable.
A 1 GB file of random bytes carries lots of information — it cannot be
compressed. Compression algorithms exploit this gap.

Rough idea (Shannon): the information of an event with probability `p` is
`-log2(p)` bits. Rare events carry more information than common ones.

```
"It will rain in the desert tomorrow" — surprising → high information
"It will be sunny in the desert tomorrow" — expected → low information
```

### Encoding things in bits

```python
# Encode a direction in 2 bits
N, E, S, W = 0b00, 0b01, 0b10, 0b11

# Encode 8 yes/no flags in a single byte
flags = 0
flags |= 0b00000001  # set "logged_in"
flags |= 0b00000100  # set "is_admin"
is_admin = bool(flags & 0b00000100)
```

This is how permission systems, file modes (`chmod`), and network protocols
pack lots of decisions into very few bytes.

## Exercises

See `exercises.py`. You will build truth tables, simplify expressions using
De Morgan, implement small predicates, and work with bits as information.
