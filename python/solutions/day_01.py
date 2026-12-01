from collections import Counter

from models.aoc_solution import AOCSolution, Dataset, Part


class Day01(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 186276, Dataset.DATA: 126865256},
        Part.PART_TWO: {Dataset.SAMPLE: 193050, Dataset.DATA: 22929900},
    }

    @property
    def parsed_data(self) -> list[int]:
        """Parse and return the input data."""
        return list(map(int, self.data.splitlines()))

    @property
    def most_common(self) -> list[int]:
        """Return list ordered by frequency."""
        return [k[0] for k in Counter(self.parsed_data).most_common()]

    def part_one(self) -> int:
        """Solve part one."""
        a, b, c = self.most_common[:3]
        return a * b * c

    def part_two(self) -> int:
        """Solve part two."""
        a, b, c = self.most_common[-3:]
        return a * b * c


if __name__ == "__main__":
    Day01().run()
