from models.aoc_solution import AOCSolution, Dataset, Part


class Day02(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 16, Dataset.DATA: 3400},
        Part.PART_TWO: {Dataset.SAMPLE: 32, Dataset.DATA: 5599},
    }

    def dist(self, current_wp: str, target_wp: str) -> int:
        """Return the distance between two waypoints."""
        waypoints = "roygbv"
        current = waypoints.index(current_wp)
        target = waypoints.index(target_wp)
        if current == target:
            return len(waypoints)
        if current < target:
            return target - current
        if current > target:
            return target - current + len(waypoints)
        raise ValueError(f"Invalid waypoints: {current_wp}, {target_wp}")

    @property
    def parsed_data(self) -> list[str]:
        """Parse and return the input data."""
        return ["r", *self.data]

    def calculate_hops(self, pattern: list[str]) -> int:
        """Calculate the total distance to follow the pattern"""
        hops = [self.dist(a, b) for a, b in zip(pattern, pattern[1:], strict=False)]
        return sum(hops)

    def part_one(self) -> int:
        """Solve part one."""
        return self.calculate_hops(self.parsed_data)

    def part_two(self) -> int:
        """Solve part two."""
        items = list(self.parsed_data)
        hops = [current := items.pop(0)]
        while items:
            options = {self.dist(current, target): target for target in items}
            furthest = max(options)
            target = options[furthest]
            hops.append(target)
            items.remove(target)
        return self.calculate_hops(hops)


if __name__ == "__main__":
    Day02().run()
