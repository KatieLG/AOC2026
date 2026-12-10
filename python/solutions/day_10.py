from collections import deque
from math import prod

from models.aoc_solution import AOCSolution, Dataset, Part

type Coord = tuple[int, int]
type Grid = list[list[str]]


class Day10(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 48384, Dataset.DATA: 31990333440},
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: None},
    }

    @property
    def parsed_data(self) -> list[Grid]:
        """Parse and return the input data."""
        regions = [region.strip() for region in self.data.split("\n\n")]
        return [[list(row) for row in grid.splitlines()] for grid in regions]

    def __post_init__(self) -> None:
        self.grids = self.parsed_data

    def display(self, grid: Grid) -> None:
        for row in grid:
            print("".join(row))

    def nbrs(self, row: int, col: int, grid: Grid) -> list[Coord]:
        """Find valid neighbours"""
        valid = []
        nr, nc = len(grid), len(grid[0])
        for dx, dy in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
            r, c = row + dy, col + dx
            if 0 <= r < nr and 0 <= c < nc and grid[r][c] != "#":
                valid.append((r, c))
        return valid

    def shortest_route(self, grid: Grid, robot: Coord) -> int:
        """Find shortest route to get robot to safety or -1 if None"""
        queue = deque([(*robot, 0)])
        seen = {robot}
        while queue:
            r, c, d = queue.popleft()
            if grid[r][c] == "S":
                return d
            for n in self.nbrs(r, c, grid):
                if n not in seen:
                    seen.add(n)
                    queue.append((*n, d + 1))
        return -1

    def robot_positions(self, grid: Grid) -> list[Coord]:
        return [(r, c) for r, row in enumerate(grid) for c, col in enumerate(row) if col == "@"]

    def region_min(self, grid: Grid) -> int:
        """Minimum instructions to get all robots to safety in a region"""
        routes = [self.shortest_route(grid, start) for start in self.robot_positions(grid)]
        return sum(routes)

    def part_one(self) -> int:
        """Solve part one."""
        shortest = [self.region_min(grid) for grid in self.grids]
        return prod(shortest)

    def part_two(self) -> None:
        """Solve part two."""
        pass


if __name__ == "__main__":
    Day10().run()
