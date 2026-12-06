from collections import defaultdict, deque

from models.aoc_solution import AOCSolution, Dataset, Part


class Day06(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 6, Dataset.DATA: 987},
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: None},
    }

    @property
    def parsed_data(self) -> list[str]:
        """Parse and return the input data."""
        return self.data.splitlines()

    def __post_init__(self) -> None:
        """Find connected nodes per number"""
        self.connections = defaultdict(set)
        for record in self.parsed_data:
            a, b = record.split("-")
            key = int(a)
            matches = {int(k) for k in b.split(",")}
            self.connections[key] |= matches
            for match in matches:
                self.connections[match] |= {key}

    def distance(self, first: int, second: int) -> int:
        """Find the shortest distance from one wire to another via edges"""
        if first == second:
            return 0

        seen = {first}
        queue = deque([(first, 0)])
        while queue:
            node, distance = queue.popleft()
            for nbr in self.connections[node]:
                if nbr == second:
                    return distance + 1
                if nbr not in seen:
                    seen.add(nbr)
                    queue.append((nbr, distance + 1))
        return 0

    def part_one(self) -> int:
        """Find the wire equal distance from all 4 corners"""
        corners = [wire for wire, nbrs in self.connections.items() if len(nbrs) == 2]
        return next(
            wire
            for wire in self.connections
            if len({self.distance(corner, wire) for corner in corners}) == 1
        )

    def part_two(self) -> int:
        """Solve part two."""
        pass


if __name__ == "__main__":
    Day06().run()
