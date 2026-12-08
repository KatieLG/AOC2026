from typing import NamedTuple

from models.aoc_solution import AOCSolution, Dataset, Part


class Sequence(NamedTuple):
    seed: str
    start: int
    length: int


class Day08(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: "dceacbed", Dataset.DATA: None},
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: None},
    }

    @property
    def parsed_data(self) -> Sequence:
        """Parse and return the input data."""
        rows = self.data.splitlines()
        return Sequence(
            seed=rows[0].split()[-1],
            start=int(rows[1].split()[-1]),
            length=int(rows[2].split()[-1]),
        )

    def __post_init__(self) -> None:
        seed, start, length = self.parsed_data
        self.seed = seed
        self.start = start
        self.length = length

    def generate(self) -> str:
        """Generate the long string from the seed"""
        idx = 0
        seq = list(self.seed)
        while len(seq) < self.start + self.length:
            seq += seq[idx : idx * 2 + 1][::-1]
            idx += 1
        return "".join(seq)

    def part_one(self) -> str:
        """Solve part one."""
        seq = self.generate()
        return seq[self.start - 1 : self.start + self.length - 1]

    def part_two(self) -> int:
        """Solve part two."""
        pass


if __name__ == "__main__":
    Day08().run()
