"""Problem domain: the space of all possible answers."""

from itertools import product


def all_pins(length: int = 4) -> list[str]:
    """Domain of all numeric PINs of a given length."""
    return [f"{n:0{length}d}" for n in range(10 ** length)]


def all_passwords(alphabet: str, length: int) -> list[str]:
    """Domain of all passwords of a given length over an alphabet."""
    return ["".join(p) for p in product(alphabet, repeat=length)]


def crack_pin(secret: str) -> str | None:
    """Brute-force the secret by exhausting the small domain."""
    for candidate in all_pins(len(secret)):
        if candidate == secret:
            return candidate
    return None


if __name__ == "__main__":
    print("Number of 4-digit PINs:", len(all_pins(4)))           # 10_000
    print("Number of 3-letter lowercase passwords:",
          len(all_passwords("abcdefghijklmnopqrstuvwxyz", 3)))  # 17_576
    print("Cracked:", crack_pin("0427"))

    # Watch the domain explode:
    for n in range(1, 7):
        print(f"4-digit alphanumeric of length {n}: {62 ** n:,}")
