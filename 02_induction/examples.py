"""Induction: spotting patterns in examples."""


def guess_next(sequence: list[int]) -> int:
    """Given a sequence with a constant difference, induce the next value."""
    diff = sequence[1] - sequence[0]
    # We assume the pattern holds — that is induction.
    return sequence[-1] + diff


def all_share_a_key(records: list[dict], key: str) -> bool:
    """Inductively check whether a key is always present in the sample."""
    return all(key in r for r in records)


if __name__ == "__main__":
    # Pattern: +3 each time. Probably 14 next.
    print(guess_next([2, 5, 8, 11]))  # 14

    # Pattern: doubling. But guess_next assumes constant difference!
    # It will be WRONG — induction can fail when the rule we picked is too narrow.
    print(guess_next([2, 4, 8, 16]))  # predicts 24, real next is 32

    api_responses = [
        {"data": [1, 2], "status": "ok"},
        {"data": [], "status": "ok"},
        {"data": [9], "status": "ok"},
    ]
    print("Always has 'data'?", all_share_a_key(api_responses, "data"))  # True (so far)
