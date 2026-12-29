"""Educational standard Langton ant on Z^2; Python 3.10+, no dependencies.

Convention: white/right, black/left, flip, then move. North is (0, 1).
The highway certificate checks a finite sufficient condition for all future
blocks, not merely a finite number of observed repetitions.
"""
from dataclasses import dataclass, field
import argparse

Point = tuple[int, int]


def add(a: Point, b: Point) -> Point:
    return a[0] + b[0], a[1] + b[1]


def sub(a: Point, b: Point) -> Point:
    return a[0] - b[0], a[1] - b[1]


def shift(a: Point, d: Point, k: int) -> Point:
    return a[0] + k * d[0], a[1] + k * d[1]


def turn(v: Point, color: int) -> Point:
    x, y = v
    return (-y, x) if color else (y, -x)


@dataclass
class Ant:
    black: set[Point] = field(default_factory=set)
    pos: Point = (0, 0)
    direction: Point = (0, 1)

    def copy(self):
        return Ant(set(self.black), self.pos, self.direction)

    def step(self) -> int:
        color = int(self.pos in self.black)
        self.direction = turn(self.direction, color)
        self.black.symmetric_difference_update({self.pos})
        self.pos = add(self.pos, self.direction)
        return color

    def inverse(self) -> int:
        old_pos = sub(self.pos, self.direction)
        old_color = int(old_pos not in self.black)
        self.black.symmetric_difference_update({old_pos})
        self.direction = turn(self.direction, 1 - old_color)
        self.pos = old_pos
        return old_color

    def run(self, steps: int) -> None:
        if steps < 0:
            raise ValueError("steps must be nonnegative")
        for _ in range(steps):
            self.step()


def lag(a: Point, b: Point, d: Point) -> int | None:
    """Integer k with b = a + k*d, or None; d must be nonzero."""
    if d == (0, 0):
        raise ValueError("translation is zero")
    i = 0 if d[0] else 1
    difference = b[i] - a[i]
    k, rem = divmod(difference, d[i])
    return k if rem == 0 and shift(a, d, k) == b else None


def certify_translation(start: Ant, period: int) -> dict:
    """Check the block at start and certify all future pure translations.

    Let B be the initial black set, V the read positions, a the first-read
    colors, D the odd-visit positions, and d the block displacement.
    For every z in V, k >= 0, require:
      a[z] == 1[z+k*d in B] XOR XOR_{l=1..k} 1[z+l*d in D].
    The first term vanishes after its last nonnegative hit; the sum
    stabilizes after the last positive hit. Consequently it suffices to
    check through max(all relevant lags, 0)+1. The actual first block
    determines its internal legality. Induction then certifies every block.
    Raises ValueError if any condition fails.
    """
    if period <= 0:
        raise ValueError("period must be positive")
    B = set(start.black)
    ant = start.copy()
    a: dict[Point, int] = {}
    D: set[Point] = set()
    word = []
    for _ in range(period):
        z = ant.pos
        bit = ant.step()
        a.setdefault(z, bit)
        D.symmetric_difference_update({z})
        word.append(bit)
    d = sub(ant.pos, start.pos)
    if d == (0, 0) or ant.direction != start.direction:
        raise ValueError("not a nonzero pure translation with equal heading")

    max_lag = 0
    for z in a:
        for b in B:
            k = lag(z, b, d)
            if k is not None and k >= 0:
                max_lag = max(max_lag, k)
        for b in D:
            k = lag(z, b, d)
            if k is not None and k > 0:
                max_lag = max(max_lag, k)
    bound = max_lag + 1

    for z, color in a.items():
        parity = 0
        for k in range(bound + 1):
            cell = shift(z, d, k)
            if k:
                parity ^= int(cell in D)
            if color != (int(cell in B) ^ parity):
                raise ValueError(f"translation incompatible at block {k}, cell {z}")

    primitive_word_period = next(
        p for p in range(1, period + 1)
        if period % p == 0 and word == word[:p] * (period // p)
    )
    return {
        "period": period,
        "primitive_color_period": primitive_word_period,
        "displacement": d,
        "visited_in_block": len(a),
        "odd_visit_cells": len(D),
        "last_checked_block": bound,
        "checks": len(a) * (bound + 1),
        "certified": True,
    }


def render(ant: Ant, radius: int = 12) -> str:
    """ASCII snapshot centered at the ant; never truncates simulation."""
    if radius < 0:
        raise ValueError("radius must be nonnegative")
    arrows = {(0, 1): "^", (1, 0): ">", (0, -1): "v", (-1, 0): "<"}
    x, y = ant.pos
    lines = []
    for j in range(y + radius, y - radius - 1, -1):
        row = []
        for i in range(x - radius, x + radius + 1):
            z = i, j
            row.append(arrows[ant.direction] if z == ant.pos else
                       "#" if z in ant.black else ".")
        lines.append("".join(row))
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", type=int, default=12000)
    parser.add_argument("--radius", type=int, default=12)
    parser.add_argument("--certify", action="store_true",
                        help="certify a 104-step block at --steps")
    args = parser.parse_args()
    ant = Ant()
    ant.run(args.steps)
    print(f"t={args.steps}, pos={ant.pos}, direction={ant.direction}, "
          f"black={len(ant.black)}")
    print(render(ant, args.radius))
    if args.certify:
        print(certify_translation(ant, 104))


if __name__ == "__main__":
    main()
