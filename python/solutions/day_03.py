from models.aoc_solution import AOCSolution, Dataset, Part


class Day03(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 91, Dataset.DATA: 292},
        Part.PART_TWO: {Dataset.SAMPLE: 196, Dataset.DATA: 1021},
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
        """For each coordinate pair, check if the two positions that would form a square
        are also coordinates"""
        squares = set()
        for a in self.coords:
            for b in self.coords:
                if a == b:
                    continue
                dx = b[1] - a[1]
                dy = b[0] - a[0]

                c = (a[0] + dx, a[1] - dy)
                d = (b[0] + dx, b[1] - dy)

                if c in self.coords and d in self.coords:
                    squares.add(tuple(sorted([a, b, c, d])))

        return len(squares)


if __name__ == "__main__":
    Day03().run()
