from collections import defaultdict, deque

from models.aoc_solution import AOCSolution, Dataset, Part


class Day06(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 6, Dataset.DATA: 987},
        Part.PART_TWO: {Dataset.SAMPLE: "12,22", Dataset.DATA: "31,53"},
    }

    @property
    def parsed_data(self) -> list[str]:
        """Parse and return the input data."""
        return self.data.splitlines()

    @property
    def positions(self) -> dict[int, tuple[int, int]]:
        """Return known coordinates of lights"""
        if self.sample:
            return {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        return {1: (47, 30), 2: (29, 59), 3: (56, 35)}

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

    def part_two(self) -> str | None:
        """Find coordinate of target based off its distance from 3 known coordinates"""
        target = 7 if self.sample else 2026
        distances = {coords: self.distance(target, id) for id, coords in self.positions.items()}
        xcoords = [c[0] for c in distances]
        ycoords = [c[1] for c in distances]
        minx, maxx, miny, maxy = min(xcoords), max(xcoords), min(ycoords), max(ycoords)
        options = set()
        for x in range(minx, maxx + 1):
            for y in range(miny, maxy + 1):
                if all(abs(x - p) + abs(y - q) == dist for (p, q), dist in distances.items()):
                    # it will be one of these :D
                    options.add((x, y))

        # in fact, happens to be the first
        x, y = list(options)[0]
        return f"{x},{y}"


if __name__ == "__main__":
    Day06().run()
