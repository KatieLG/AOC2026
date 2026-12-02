from models.aoc_solution import AOCSolution, Dataset, Part


class Day02(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 16, Dataset.DATA: None},
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: None},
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

    def part_one(self) -> int:
        """Solve part one."""
        hops = [self.dist(a, b) for a, b in zip(self.parsed_data, self.parsed_data[1:])]
        return sum(hops)

    def part_two(self) -> int:
        """Solve part two."""
        pass


if __name__ == "__main__":
    Day02().run()
