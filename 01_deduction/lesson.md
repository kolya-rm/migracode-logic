# Deduction

> Reasoning from **general rules** to a **specific conclusion** that is definitely true.

If the rules (premises) are true, the conclusion **must** be true. There is no guessing.

## Classic example

1. All humans are mortal. *(general rule)*
2. Socrates is a human. *(specific fact)*
3. Therefore, Socrates is mortal. *(certain conclusion)*

## Why it matters in programming

Every `if` statement is a deduction:

> *Rule:* if the user is not logged in, redirect to the login page.
> *Fact:* this user is not logged in.
> *Conclusion:* redirect.

Type systems, validation rules, and access control are all deductive.

## In Python

```python
def can_vote(age: int, citizen: bool) -> bool:
    # Rule: a person can vote if they are 18+ AND a citizen
    return age >= 18 and citizen

# Fact: Maria is 20 and a citizen
# Conclusion (deduced): Maria can vote
print(can_vote(20, True))  # True — guaranteed by the rule
```

## Watch out

Deduction is only as good as its premises. If a rule is wrong, the conclusion
can be confidently wrong:

- *Rule:* All birds can fly. *(false!)*
- *Fact:* A penguin is a bird.
- *Conclusion:* A penguin can fly. *(confidently wrong)*

## Exercises

See `exercises.py`. You will:

1. Write deductive rules as functions.
2. Identify which conclusions are guaranteed vs. merely likely.
3. Find the bad premise in a broken deduction.
