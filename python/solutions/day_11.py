from models.aoc_solution import AOCSolution, Dataset, Part


class Day11(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 3545, Dataset.DATA: None},
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: None},
    }

    @property
    def parsed_data(self) -> list[str]:
        """Parse and return the input data."""
        return self.data.splitlines()

    def part_one(self) -> int:
        """Solve part one."""
        acc = 2026
        for line in self.parsed_data:
            value = line[line.index("=") + 1 :]
            acc = eval(f"{value} else acc" if "if" in value else value)
        return acc

    def part_two(self) -> int:
        """Solve part two."""
        pass


if __name__ == "__main__":
    Day11().run()
