import itertools
import math

from models.aoc_solution import AOCSolution, Dataset, Part


class Day04(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 16, Dataset.DATA: 8101},
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: None},
    }

    @property
    def parsed_data(self) -> list[str]:
        """Parse and return the input data."""
        return self.data.splitlines()

    def valid(self, pattern: str, barcode: str) -> bool:
        """Check if the repeating pattern will form the barcode"""
        repeats = math.ceil(len(barcode) / len(pattern))
        match = True
        for a, b in zip(pattern * repeats, barcode, strict=False):
            if a != b and b != "?":
                match = False
        return match

    def minimum(self, barcode: str) -> int:
        """Calculate min instructions to print the barcode"""
        i = 1
        while i < len(barcode):
            subset = barcode[:i]
            options = itertools.product("roygbv", repeat=subset.count("?"))
            for replacements in options:
                formed = subset
                for r in replacements:
                    formed = formed.replace("?", r, count=1)
                if self.valid(formed, barcode):
                    return i
            i += 1
        return i

    def part_one(self) -> int:
        """Solve part one."""
        lengths = [self.minimum(barcode) for barcode in self.parsed_data]
        return sum(lengths)

    def part_two(self) -> int:
        """Solve part two."""
        pass


if __name__ == "__main__":
    Day04().run()
