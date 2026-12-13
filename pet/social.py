"""Decides which pets say hello to each other."""
from dataclasses import dataclass

CALM = ("idle", "walk", "sit")


@dataclass(frozen=True)
class Seen:
    x: float
    y: float
    mode: str


def greetings(pets, reach):
    """Pairs of positions in `pets` that are calm and close; nobody twice."""
    pairs, taken = [], set()
    for first, a in enumerate(pets):
        for second in range(first + 1, len(pets)):
            b = pets[second]
            close = abs(a.x - b.x) < reach and abs(a.y - b.y) < reach / 2
            if close and a.mode in CALM and b.mode in CALM and not taken & {first, second}:
                pairs.append((first, second))
                taken |= {first, second}
    return pairs
