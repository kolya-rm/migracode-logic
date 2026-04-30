# Abduction

> Reasoning to the **best explanation** for all the evidence we observe.

You see effects; you guess the most likely cause. Abduction is what doctors,
detectives, and debuggers do every day.

## Classic example

- The grass is wet.
- Possible explanations: it rained, the sprinkler was on, a pipe burst, dew.
- The sky is also cloudy and the street is wet.
- *Best explanation:* it rained.

## Why it matters in programming

Debugging is almost pure abduction:

> *Evidence:* the page shows "undefined" where the username should be.
> *Possible causes:* user not logged in, API returned no name, frontend reads the wrong field, race condition.
> *Best explanation given the rest of the evidence:* the API field was renamed.

## In Python

```python
def diagnose(symptoms: set[str]) -> str:
    if {"fever", "cough", "loss_of_smell"} <= symptoms:
        return "likely flu or covid"
    if {"rash", "itching"} <= symptoms:
        return "likely allergic reaction"
    return "needs more evidence"
```

The diagnosis is **not certain**. It is the *best fit* for the observations.

## Abduction vs induction vs deduction

| Type       | Direction                          | Certainty       |
|------------|------------------------------------|-----------------|
| Deduction  | Rule + case → result               | Certain         |
| Induction  | Case + result → rule               | Probable        |
| Abduction  | Rule + result → case (cause)       | Plausible guess |

## Watch out

- **Multiple explanations may fit.** Pick the simplest that explains *all* evidence (Occam's razor).
- **Confirmation bias.** Don't ignore evidence that doesn't fit your favorite theory.
- **Always try to falsify the leading guess** before acting on it (next topic!).

## Exercises

See `exercises.py`. You will write functions that pick the best explanation
from a set of candidates given some observations.
