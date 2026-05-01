"""Abduction exercises."""


# Exercise 1
# A program won't start. Given the error message, return the most likely cause.
# Handle at least these messages:
#   "ModuleNotFoundError: No module named 'requests'"  -> "missing dependency"
#   "PermissionError: [Errno 13] Permission denied"    -> "file permissions"
#   "SyntaxError: invalid syntax"                      -> "typo in source code"
#   "ConnectionRefusedError"                           -> "service is down"
# Anything else                                        -> "unknown — investigate"
def diagnose(error_message: str) -> str:
    if error_message == "ModuleNotFoundError: No module named 'requests'":
        return "missing dependency"
    if error_message == "PermissionError: [Errno 13] Permission denied":
        return "file permissions"
    if error_message == "SyntaxError: invalid syntax":
        return "typo in source code"
    if error_message == "ConnectionRefusedError":
        return "service is down"
    return "unknown — investigate"


# Exercise 2
# A "bug report" is a set of observed symptoms. Each candidate bug
# predicts a set of symptoms. Return the bug that explains the MOST
# of the observed symptoms. Ties: return any of the tied names.
def most_likely_bug(symptoms: set[str], candidates: dict[str, set[str]]) -> str:
    result = next(iter(candidates))
    for key in candidates:
        if len(candidates[key] & symptoms) > len(candidates[result] & symptoms):
            result = key
    return result


# Exercise 3 — beware over-confident abduction.
# Two suspects could explain a crime scene. Suspect A explains 3 of 5 clues.
# Suspect B explains 4 of 5 clues but contradicts one clue (the alibi).
# Which one should we accuse? Write your answer and reasoning as a comment.
#
# YOUR ANSWER:
# Suspect B
# YOUR REASONING:
# Because of his 1 contradicts clue make impossible his explanation.

if __name__ == "__main__":
    assert diagnose("ModuleNotFoundError: No module named 'requests'") == "missing dependency"
    assert diagnose("ConnectionRefusedError") == "service is down"
    assert diagnose("???") == "unknown — investigate"

    symptoms = {"slow_load", "timeout", "high_cpu"}
    candidates = {
        "n_plus_one_query": {"slow_load", "timeout"},
        "infinite_loop":    {"high_cpu", "timeout", "slow_load"},
        "css_bug":          {"layout_broken"},
    }
    assert most_likely_bug(symptoms, candidates) == "infinite_loop"
    print("All exercises passed!")
