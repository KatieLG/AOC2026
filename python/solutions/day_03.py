from functools import cached_property

from models.aoc_solution import AOCSolution, Dataset, Part


class Day03(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 2, Dataset.DATA: None},
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: None},
    }

    @property
    def parsed_data(self) -> list[list[int]]:
        """Parse and return the input data."""
        return [[k == "#" for k in row] for row in self.data.splitlines()]

    def __post_init__(self) -> None:
        self.coords = {
            (r, c)
            for r in range(len(self.parsed_data))
            for c in range(len(self.parsed_data[0]))
            if self.parsed_data[r][c]
        }

    def part_one(self) -> int:
        """Solve part one."""
        squares = 0
        for a in self.coords:
            for b in self.coords:
                # safe to look at just those where dy=0, dx>0
                dx = a[0] - b[0]
                dy = a[1] - b[1]
                if a ==b or dy or dx <= 0:
                    continue
                left = (a[0], a[1] + dx)
                right = (b[0], b[1] + dx)
                
                if left in self.coords and right in self.coords:
                    squares += 1
        return squares

    def part_two(self) -> int:
        """Solve part two."""
        pass


if __name__ == "__main__":
    Day03().run()
