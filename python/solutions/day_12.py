import heapq
import itertools
from collections import deque
from dataclasses import dataclass
from functools import cached_property

from models.aoc_solution import AOCSolution, Dataset, Part

type Coord = tuple[int, int]
type CostMatrix = dict[tuple[str, str], int | None]

DIRECTIONS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE = {"U": "D", "L": "R", "D": "U", "R": "L"}
COMBOS = [(a, b) for a, b in itertools.product("UDLR", "UDLR") if a != b]


@dataclass
class Tile:
    room: str
    recursive: list[list[str]]
    mundane: list[list[str]]

    def dist(self, exit_1: str, exit_2: str) -> int | None:
        """Calculate number of moves to get from exit 1 to exit 2, None if none"""
        size = len(self.mundane)
        mid = size // 2
        exits = {"U": (0, mid), "D": (size - 1, mid), "L": (mid, 0), "R": (mid, size - 1)}

        a, b = exits[exit_1], exits[exit_2]
        queue = deque([(a, 1)])
        seen = {a}

        while queue:
            (r, c), dist = queue.popleft()
            seen.add((r, c))
            if (r, c) == b:
                return dist
            for dr, dc in DIRECTIONS.values():
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < size
                    and 0 <= nc < size
                    and self.mundane[nr][nc] == "."
                    and (nr, nc) not in seen
                ):
                    queue.append(((nr, nc), dist + 1))
        return None

    @cached_property
    def costs(self) -> CostMatrix:
        """For every combination of exits, the shortest distance or None to traverse"""
        return {(a, b): self.dist(a, b) for a, b in COMBOS}


class Day12(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 19472200, Dataset.DATA: None},
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: None},
    }

    def parse_group(self, group: str) -> Tile:
        room, recursive, mundane = group.strip().split("\n\n")
        return Tile(
            room=room.strip()[1],
            recursive=[list(row) for row in recursive.strip().splitlines()],
            mundane=[list(row) for row in mundane.strip().splitlines()],
        )

    @property
    def parsed_data(self) -> list[Tile]:
        """Parse and return the input data."""
        groups = self.data.split("Room")[1:]
        return [self.parse_group(group) for group in groups]

    def __post_init__(self) -> None:
        self.tiles = {tile.room: tile for tile in self.parsed_data}
        self.size = len(self.tiles["T"].mundane)
        midpoint = self.size // 2
        self.exits = {
            "U": (0, midpoint),
            "D": (self.size - 1, midpoint),
            "L": (midpoint, 0),
            "R": (midpoint, self.size - 1),
        }
        self.recursive = self.tiles["T"].recursive
        self.raw_costs = {room: tile.costs for room, tile in self.tiles.items()}

    def recursive_dist(
        self, *, room: str, start: str, target: str, costs: dict[str, CostMatrix]
    ) -> int | None:
        """Calculate the lowest cost to reach the target using the individual room costs"""
        grid = self.tiles[room].recursive
        goal = (*self.exits[target], target)

        heap: list[tuple[int, int, int, str]] = [(0, *self.exits[start], start)]
        seen = set()

        while heap:
            dist, r, c, room_entry = heapq.heappop(heap)
            if (r, c, room_entry) == goal:
                return dist
            if (r, c, room_entry) in seen:
                continue
            seen.add((r, c, room_entry))

            room_costs = costs[grid[r][c]]
            for room_exit, (dr, dc) in DIRECTIONS.items():
                if room_entry == room_exit:
                    continue

                if (cost := room_costs[(room_entry, room_exit)]) is None:
                    continue

                new_dist = dist + cost
                nr, nc = r + dr, c + dc

                if (r, c, room_exit) == goal:
                    # solution, but not necessarily cheapest so queue it
                    heapq.heappush(heap, (new_dist, *goal))
                elif 0 <= nr < self.size and 0 <= nc < self.size:
                    heapq.heappush(heap, (new_dist, nr, nc, OPPOSITE[room_exit]))
        return None

    def traversal_cost(
        self, room: str, start: str, target: str, costs: dict[str, CostMatrix], depth: int
    ) -> int | None:
        """Calculate the cost of going from start to target at the given depth"""
        if depth == 0:
            return self.recursive_dist(
                room=room,
                start=start,
                target=target,
                costs=costs,
            )
        # Costs at the next iteration
        new_costs = {
            tile.room: {
                (a, b): self.recursive_dist(room=tile.room, start=a, target=b, costs=costs)
                for (a, b) in COMBOS
            }
            for tile in self.tiles.values()
        }
        return self.traversal_cost(
            room=room, start=start, target=target, costs=new_costs, depth=depth - 1
        )

    def part_one(self) -> int | None:
        """Solve part one."""
        if cost := self.traversal_cost(
            room="T", start="L", target="R", costs=self.raw_costs, depth=8
        ):
            # cost is number of tiles, which is 1 more than number of moves
            return cost - 1
        return None

    def part_two(self) -> None:
        """No part 2 for day 12."""
        return


if __name__ == "__main__":
    Day12().run()
