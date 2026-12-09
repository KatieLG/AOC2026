from typing import NamedTuple

from models.aoc_solution import AOCSolution, Dataset, Part


class Nbrs(NamedTuple):
    must: list[tuple[int, int]]
    possible: list[tuple[int, int]]
    total: int


type Coord = tuple[int, int]


class Day09(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 1853455, Dataset.DATA: 7947347634},
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: None},
    }
    PRINT = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    LINKS = {
        "|": [(0, -1), (0, 1)],
        "-": [(-1, 0), (1, 0)],
        "F": [(1, 0), (0, 1)],
        "7": [(-1, 0), (0, 1)],
        "L": [(1, 0), (0, -1)],
        "J": [(-1, 0), (0, -1)],
    }

    @property
    def parsed_data(self) -> list[list[str]]:
        """Parse and return the input data."""
        return [list(row) for row in self.data.splitlines()]

    def __post_init__(self) -> None:
        self.grid = self.parsed_data
        self.rows = len(self.grid)
        self.cols = len(self.grid[0])

    def lookup(self, r: int, c: int, connections: list[Coord]) -> str:
        """Lookup the link from the neighbours"""
        relative = [(cc - c, cr - r) for (cr, cc) in connections]
        for key, nbrs in self.LINKS.items():
            if sorted(relative) == sorted(nbrs):
                return key
        raise ValueError(f"Invalid list of connections: {relative}, must be called with exactly 2")

    def nbrs(self, row: int, col: int) -> Nbrs:
        """Calculate all the possible nbrs of (x, y) given obstructions/edges"""
        must: list[Coord] = []
        possible: list[Coord] = []
        for r, c in [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]:
            dy = row - r
            dx = col - c
            if 0 <= r < self.rows and 0 <= c < self.cols and (value := self.grid[r][c]) != "#":
                if value == ".":
                    possible.append((r, c))
                for key, connector in self.LINKS.items():
                    if value == key and (dx, dy) in connector:
                        must.append((r, c))
                        break
        return Nbrs(must, possible, len(must) + len(possible))

    def update(self) -> bool:
        """Iterate on the grid, filling in tiles where connectors are known
        return True if anything changed else False"""
        changed = False
        for r, row in enumerate(self.grid):
            for c, col in enumerate(row):
                if col != ".":
                    continue
                nbrs = self.nbrs(r, c)
                if len(nbrs.must) == 2:
                    self.grid[r][c] = self.lookup(r, c, nbrs.must)
                    changed = True
                elif nbrs.total == 2:
                    joined = [*nbrs.must, *nbrs.possible]
                    self.grid[r][c] = self.lookup(r, c, joined)
                    changed = True
        return changed

    def display(self) -> None:
        """print grid"""
        for row in self.grid:
            print("".join(row))

    def print_cost(self) -> int:
        return sum(
            self.PRINT.get(col, 0) * (1 + r + 1000 * c)
            for r, row in enumerate(self.grid)
            for c, col in enumerate(row)
        )

    def part_one(self) -> int:
        """Solve part one."""
        while self.update():
            pass
        return self.print_cost()

    def part_two(self) -> None:
        """Solve part two."""
        pass


if __name__ == "__main__":
    Day09().run()
