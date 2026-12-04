
from models.aoc_solution import AOCSolution, Dataset, Part


class Day04(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 16, Dataset.DATA: 8101},
        Part.PART_TWO: {Dataset.SAMPLE: 16, Dataset.DATA: 1628},
    }

    @property
    def parsed_data(self) -> list[str]:
        """Parse and return the input data."""
        return self.data.splitlines()

    def valid(self, pattern: list[str], barcode: str) -> bool:
        """Check if the repeating pattern will form the barcode"""
        match = True
        period = len(pattern)
        for i, c in enumerate(barcode):
            if c != "?":
                idx = i % period
                if pattern[idx] == "?":
                    # try assigning this colour to the pattern and continuing check
                    pattern[idx] = c
                if pattern[idx] != c:
                    match = False

        return match

    def minimum(self, barcode: str) -> int:
        """Calculate min instructions to print the barcode"""
        for i in range(1, len(barcode)):
            if self.valid(list(barcode[:i]), barcode):
                return i
        return i

    def part_one(self) -> int:
        """Solve part one."""
        lengths = [self.minimum(barcode) for barcode in self.parsed_data]
        return sum(lengths)

    def part_two(self) -> int:
        """Solve part two."""
        barcode = "".join(self.parsed_data)
        return self.minimum(barcode)


if __name__ == "__main__":
    Day04().run()
