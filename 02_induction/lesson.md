# Induction

> Reasoning from **specific examples** to form a **general pattern** that is *probably* true.

Induction never gives certainty — only confidence that grows with more evidence.

## Classic example

- The sun rose today.
- The sun rose yesterday.
- The sun rose every day for the last 10,000 years.
- *Inductive conclusion:* the sun will rise tomorrow. *(very probable, not guaranteed)*

## Why it matters in programming

- **Debugging:** "It crashes for inputs 3, 7, and 12 — they're all odd. Hypothesis: it crashes on odd numbers."
- **Testing:** unit tests prove the function works for the cases tried, not for *all* cases.
- **Machine learning:** the entire field is induction — generalize from training examples.
- **Pattern recognition:** spotting that a list of API responses always has a `data` key.

## In Python

```python
samples = [(1, 1), (2, 4), (3, 9), (4, 16), (5, 25)]
# Inductive guess: f(n) = n ** 2
# Probably true — but a single counter-example would break it.
```

## Induction vs deduction

| Deduction                              | Induction                                |
|----------------------------------------|------------------------------------------|
| General → specific                     | Specific → general                       |
| Certain (if premises true)             | Probable                                 |
| `if age >= 18: can_vote = True`        | "Every test passes, so the code works."  |

## Watch out

- **Sample size matters.** Three examples is a hunch, not a pattern.
- **Selection bias.** If you only test even numbers, you can't generalize about odd ones.
- **A single counter-example destroys an induction.** (See: Falsification, topic 04.)

## Exercises

See `exercises.py`. You will infer rules from examples and then look for
counter-examples that break them.
