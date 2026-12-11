from typing import Literal, NamedTuple, cast

from models.aoc_solution import AOCSolution, Dataset, Part


class Equation(NamedTuple):
    min: int | None
    max: int | None
    op: Literal["-", "+"]
    value: int


class Day11(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 3545, Dataset.DATA: 2202994580},
        Part.PART_TWO: {Dataset.SAMPLE: 40, Dataset.DATA: 192020677947256},
    }

    @property
    def parsed_data(self) -> list[str]:
        """Parse and return the input data."""
        return self.data.splitlines()

    def parse_line(self, line: str) -> Equation:
        """split into parts and evalue relevant parts"""
        elements = line.split()
        _, _, a, op, b, _, _, sym, value, *_ = elements + [0] * 4

        return Equation(
            min=int(value) if sym == ">" else None,
            max=int(value) if sym == "<" else None,
            op=cast(Literal["-", "+"], op),
            value=int(a if op == "-" else b),
        )

    def __post_init__(self) -> None:
        self.equations = [self.parse_line(line) for line in self.parsed_data]

    def merge(self, ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
        """merge the adjacent ranges"""
        merged = []
        prev = None
        for r in sorted(ranges):
            if prev and (prev[1] >= r[0] - 1):
                merged[-1] = prev = (prev[0], max(prev[1], r[1]))
            else:
                merged.append(prev := r)
        return merged

    def reverse(self, start: int) -> list[tuple[int, int]]:
        """Go through equations in reverse order taking ranges that would hit the target"""
        ranges = [(start, start)]
        for eq in self.equations[::-1]:
            new = []

            def clamp_ranges(
                ranges: list[tuple[int, int]],
                minimum: int | None = None,
                maximum: int | None = None,
            ) -> list[tuple[int, int]]:
                """Clamp each range"""
                clamped = []
                for a, b in ranges:
                    if minimum is not None:
                        a = max(a, minimum)
                    if maximum is not None:
                        b = min(b, maximum)
                    if a <= b:
                        clamped.append((a, b))
                return clamped

            def shift(a: int, b: int, eq: Equation = eq) -> tuple[int, int]:
                """Shift a range by the inverse of the applied operation"""
                if eq.op == "+":
                    return a - eq.value, b - eq.value
                return eq.value - b, eq.value - a

            shifted = [shift(a, b) for a, b in ranges]

            if not eq.min and not eq.max:
                # easy case - ranges just shift
                new = shifted
            elif eq.min:
                # case1: target = <eval> if acc > min
                # keep only those where result has acc > min
                c1 = clamp_ranges(shifted, minimum=eq.min + 1)
                # case2: target = acc if acc <= min
                # keep only those where original range had acc <= min
                c2 = clamp_ranges(ranges, maximum=eq.min)
                new = self.merge([*c1, *c2])

            elif eq.max:
                # case1: target = <eval> if acc < max
                # keep only those where result has acc < max
                c1 = clamp_ranges(shifted, maximum=eq.max - 1)
                # case2: target = acc if acc >= max
                # keep only those where original range had acc >= max
                c2 = clamp_ranges(ranges, minimum=eq.max)
                new = self.merge([*c1, *c2])

            ranges = new
        return ranges

    def evaluate(self, start: int) -> int:
        """Iterate over equations applying each"""
        for eq in self.equations:
            if not (eq.min and start <= eq.min) and not (eq.max and start >= eq.max):
                if eq.op == "+":
                    start += eq.value
                else:
                    start = eq.value - start
        return start

    def part_one(self) -> int:
        """Solve part one."""
        return self.evaluate(2026)

    def part_two(self) -> int:
        """Solve part two."""
        ranges = self.reverse(2026)
        return sum(b - a + 1 for a, b in ranges)


if __name__ == "__main__":
    Day11().run()
