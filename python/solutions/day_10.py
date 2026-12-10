from collections import deque
from math import prod

from models.aoc_solution import AOCSolution, Dataset, Part

type Coord = tuple[int, int]
type Grid = list[list[str]]


class Day10(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 48384, Dataset.DATA: 31990333440},
        Part.PART_TWO: {Dataset.SAMPLE: 11424, Dataset.DATA: None},
    }
    DIRECTIONS = [(-1, 0), (1, 0), (0, 1), (0, -1)]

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
        for dx, dy in self.DIRECTIONS:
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

    def apply(self, *, pos: Coord, direction: Coord, grid: Grid) -> Coord:
        """Move the robot 1 from pos in direction if valid"""
        r, c = pos
        dr, dc = direction
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] != "#":
            return (nr, nc)
        return (r, c)

    def shortest_broadcast(self, grid: Grid) -> int:
        """Shortest set of instructions to broadcast all robots to safety"""
        robots = self.robot_positions(grid)
        queue = deque([(robots, 0)])
        seen = {(*robots,)}
        while queue:
            positions, d = queue.popleft()
            if all(grid[r][c] == "S" for r, c in positions):
                return d
            for dir in self.DIRECTIONS:
                new = tuple(self.apply(pos=robot, direction=dir, grid=grid) for robot in positions)
                if new not in seen:
                    seen.add(new)
                    queue.append((list(new), d + 1))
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

    def part_two(self) -> int:
        """Solve part two."""
        total = 0
        for grid in self.grids:
            shortest = self.shortest_broadcast(grid)
            print(f"{shortest=}")
            total *= shortest
        return total

        shortest = [self.shortest_broadcast(grid) for grid in self.grids]
        print(shortest)
        return prod(shortest)


if __name__ == "__main__":
    Day10().run()
