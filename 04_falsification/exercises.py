"""Falsification exercises.

The functions below all CLAIM to do something correctly.
Your job: write inputs that PROVE THEM WRONG.
"""


def reverse_words(sentence: str) -> str:
    """Claim: reverses the order of words in a sentence."""
    return " ".join(sentence.split(" ")[::-1])


def is_positive(n: int) -> bool:
    """Claim: returns True if and only if n is a positive integer."""
    return n > 0


def first_duplicate(items: list) -> object:
    """Claim: returns the first item that appears more than once,
    or None if there are no duplicates."""
    seen = []
    for x in items:
        if x in seen:
            return x
        seen.append(x)
    return None


# Exercise — write at least 2 inputs that FALSIFY each claim.
# (Hint: think about empty inputs, whitespace, types, very large/small values,
# non-hashable items, unicode, ordering...)
def falsify_reverse_words() -> list[str]:
    # Each item is an input string that demonstrates a problem.
    # TODO: add inputs that show the function is wrong or unclear.
    return ["Hello world!", "Open the pod bay door, HAL!"]


def falsify_is_positive() -> list:
    # Inputs that show is_positive doesn't really do what it claims.
    # TODO
    return [True, 2.0]


def falsify_first_duplicate() -> list[list]:
    # Lists that break first_duplicate (think about types or performance).
    # TODO
    return [[1, 2, True], [False, 2, 0]]

if __name__ == "__main__":
    rw = falsify_reverse_words()
    ip = falsify_is_positive()
    fd = falsify_first_duplicate()
    assert len(rw) >= 2, "Find at least 2 inputs that falsify reverse_words"
    assert len(ip) >= 2, "Find at least 2 inputs that falsify is_positive"
    assert len(fd) >= 2, "Find at least 2 inputs that falsify first_duplicate"
    print("Falsifiers collected:")
    print("  reverse_words:", rw)
    print("  is_positive:  ", ip)
    print("  first_duplicate:", fd)
