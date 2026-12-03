
from models.aoc_solution import AOCSolution, Dataset, Part


class Day03(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 1, Dataset.DATA: 292},
        Part.PART_TWO: {Dataset.SAMPLE: 5, Dataset.DATA: None},
    }

    @property
    def parsed_data(self) -> list[list[int]]:
        """Parse and return the input data."""
        return [[k == "#" for k in row] for row in self.data.splitlines()]

    def __post_init__(self) -> None:
        grid = self.parsed_data
        self.coords = {(r, c) for r in range(len(grid)) for c in range(len(grid[0])) if grid[r][c]}
        self.rows = len(self.coords)
        self.cols = len(next(iter(self.coords)))

    def part_one(self) -> int:
        """For each coordinate, check along the column for another one
        then check if the two corners of the square that forms are also coords"""
        squares = 0
        for t in self.coords:
            for r in range(t[0] + 1, self.rows):
                if (r, t[1]) in self.coords:
                    dy = r - t[0]
                    rt = (t[0], t[1] + dy)
                    rb = (r, t[1] + dy)

                    if rt in self.coords and rb in self.coords:
                        squares += 1
        return squares

    def part_two(self) -> int:
        """Solve part two."""
        pass


if __name__ == "__main__":
    Day03().run()
