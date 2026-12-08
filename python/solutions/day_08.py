from math import isqrt
from typing import NamedTuple

from models.aoc_solution import AOCSolution, Dataset, Part


class Sequence(NamedTuple):
    seed: str
    start: int
    length: int


class Day08(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: "dceacbed", Dataset.DATA: "gvcnrpvcfwrngvcn"},
        Part.PART_TWO: {Dataset.SAMPLE: "edebcaac", Dataset.DATA: "gnfwrrncvgnfrpvg"},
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
        self.long = start + 100000000000000

    def iterations(self, start: int, target: int) -> int:
        """Calculate the number of iterations required to reach target length"""
        # start + i(i+1)/2 = target
        d = target - start
        i = (isqrt(8 * d + 1) - 1) // 2
        if i * (i + 1) // 2 < d:
            i += 1
        return i

    def original_index(self, inflated_index: int, iterations: int) -> int:
        """Given a letter position in the password, where did it comes from"""
        # target - i - (i-1) - (i-2) ... = start (which is <= min_length)
        pos = inflated_index
        ls = len(self.seed)
        while pos >= ls:
            iterations = self.iterations(ls, pos + 1)  # iterations to get to the inflated pos
            # i(i-1)/2 + ls = pos
            block_position = pos - ls - (iterations * (iterations - 1) // 2)
            assert 0 <= block_position < iterations, (pos, ls, iterations, block_position)
            pos = 2 * (iterations - 1) - block_position
        return pos

    def generate(self, target_start: int, length: int) -> str:
        """Generate the password from the long version of the seed
        Hop backwards from the final length to determine the original letters."""
        start = len(self.seed)
        iterations = self.iterations(start, target_start + length)
        password = ""
        for i in range(length):
            inflated_index = target_start + i
            original_index = self.original_index(inflated_index - 1, iterations)
            password += self.seed[original_index]
        return password

    def part_one(self) -> str:
        """Solve part one."""
        return self.generate(target_start=self.start, length=self.length)

    def part_two(self) -> str:
        """Solve part two."""
        return self.generate(target_start=self.long, length=self.length)


if __name__ == "__main__":
    Day08().run()
