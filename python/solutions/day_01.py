from collections import Counter

from models.aoc_solution import AOCSolution, Dataset, Part


class Day01(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 186276, Dataset.DATA: None},
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: None},
    }

    @property
    def parsed_data(self) -> list[int]:
        """Parse and return the input data."""
        return list(map(int, self.data.splitlines()))

    def part_one(self) -> int:
        """Solve part one."""
        common = Counter(self.parsed_data)
        a, b, c = [k[0] for k in common.most_common(3)]
        return a * b * c

    def part_two(self) -> int:
        """Solve part two."""
        pass


if __name__ == "__main__":
    Day01().run()
