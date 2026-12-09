import itertools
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
        Part.PART_TWO: {Dataset.SAMPLE: 2663193, Dataset.DATA: 8712366790},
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

    def nbrs(self, row: int, col: int, *, check_chain: bool) -> Nbrs:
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

        if check_chain and len(must) == 1 and sum(r.count(".") for r in self.grid) > 2:
            # the chain holds the ends as well, including either in the nbrs would close the loop
            chain = self.get_loop(must[0])
            possible = [p for p in possible if p not in chain]

        return Nbrs(must, possible, len(must) + len(possible))

    def update(self, check_chain: bool) -> bool:
        """Iterate on the grid, filling in tiles where connectors are known
        return True if anything changed else False"""
        changed = False
        for r, row in enumerate(self.grid):
            for c, col in enumerate(row):
                if col != ".":
                    continue
                nbrs = self.nbrs(r, c, check_chain=check_chain)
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

    def printing_cost(self) -> int:
        return sum(
            self.PRINT.get(col, 0) * (1 + r + 1000 * c)
            for r, row in enumerate(self.grid)
            for c, col in enumerate(row)
        )

    def populate(self, check_chain: bool) -> None:
        """Populate all damaged traces with correct ones where they can be deduced"""
        while self.update(check_chain):
            pass

    def get_loop(self, coord: Coord) -> set[Coord]:
        """Find all the coords within the loop containing coord (allow for incomplete loop)"""
        seen = set()
        loop = [coord]
        while loop:
            r, c = loop.pop()
            if (r, c) in seen or not (0 <= r < self.rows and 0 <= c < self.cols):
                continue
            seen.add((r, c))
            loop += [(r + dy, c + dx) for dx, dy in self.LINKS.get(self.grid[r][c], [])]
        return seen

    def valid(self) -> bool:
        """Check if the grid forms one single loop
        Check links all join first, then check the first loop covers all the traces"""
        traces = [
            (r, c) for r, row in enumerate(self.grid) for c, t in enumerate(row) if t in self.LINKS
        ]
        for r, c in traces:
            for dx, dy in self.LINKS[self.grid[r][c]]:
                row, col = r + dy, c + dx
                if not (0 <= row < self.rows and 0 <= col < self.cols):
                    return False
                other = self.grid[row][col]
                if other not in self.LINKS or (-dx, -dy) not in self.LINKS[other]:
                    return False

        loop = self.get_loop(traces[0])
        return len(loop) == len(traces)

    def copy(self) -> list[list[str]]:
        """Return a copy of the grid"""
        return [row[:] for row in self.grid]

    def search(self) -> bool:
        """Guess valid tiles with backtracking until solved, returning True when solved"""
        self.populate(check_chain=True)
        missing = [(r, c) for r, row in enumerate(self.grid) for c, t in enumerate(row) if t == "."]
        if not missing:
            return self.valid()

        # pick the missing tile with the least nbrs for guessing
        r, c = min(missing, key=lambda p: self.nbrs(*p, check_chain=True).total)
        saved = self.copy()
        n = self.nbrs(r, c, check_chain=True)
        if len(n.must) > 2:
            return False
        for guess in itertools.combinations(n.possible, 2 - len(n.must)):
            self.grid[r][c] = self.lookup(r, c, [*n.must, *guess])
            if self.search():
                return True
            self.grid = [row[:] for row in saved]
        return False

    def part_one(self) -> int:
        """Solve part one."""
        self.populate(check_chain=False)
        return self.printing_cost()

    def part_two(self) -> int | None:
        """Solve part two."""
        self.search()
        return self.printing_cost()


if __name__ == "__main__":
    Day09().run()
