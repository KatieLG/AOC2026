from collections import Counter

from models.aoc_solution import AOCSolution, Dataset, Part


class Day01(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 186276, Dataset.DATA: 126865256},
        Part.PART_TWO: {Dataset.SAMPLE: 193050, Dataset.DATA: 22929900},
    }

    @property
    def parsed_data(self) -> Counter[int]:
        """Parse and return the input data."""
        return Counter(map(int, self.data.splitlines()))

    def part_one(self) -> int:
        """Solve part one."""
        a, b, c = [k[0] for k in self.parsed_data.most_common(3)]
        return a * b * c

    def part_two(self) -> int:
        """Solve part two."""
        least_common = self.parsed_data.most_common()[-3:]
        a, b, c = [k[0] for k in least_common]
        return a * b * c


if __name__ == "__main__":
    Day01().run()
