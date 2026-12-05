import itertools
import re

from models.aoc_solution import AOCSolution, Dataset, Part


class Day05(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 4268, Dataset.DATA: 14502},
        Part.PART_TWO: {Dataset.SAMPLE: 35332647, Dataset.DATA: 41934935},
    }

    @property
    def parsed_data(self) -> list[str]:
        """Parse and return the input data."""
        return self.data.split()

    def apply(self, *, number: str, button: str) -> str:
        """Apply the button press"""
        text = button[1:-1]
        if m := re.match(r"\*(\d)", text):
            new = f"{int(number) * int(m.group(1))}"
        elif m := re.match(r"\/(\d)", text):
            new = f"{int(int(number) / int(m.group(1)))}"
        elif m := re.match(r"(\d)\->(\d)", text):
            new = number.replace(m.group(1), m.group(2))
        elif m := re.match(r"(\d)", text):
            new = number + m.group(1)
        elif text == "bksp":
            new = number[:-1] or "0"
        elif text == "oct":
            new = oct(int(number))[2:]

        new = str(int(new))
        return new if len(new) <= 4 else number

    def part_one(self) -> int:
        """Solve part one."""
        options = set()
        for group in itertools.product(*[self.parsed_data] * 3):
            number = "0"
            for button in group:
                number = self.apply(number=number, button=button)
            options.add(int(number))
        return sum(options)

    def part_two(self) -> int:
        """Solve part two."""
        reachable = {"0"}
        new = {"0"}
        while new:
            unseen = set()
            for number in new:
                for button in self.parsed_data:
                    new = self.apply(number=number, button=button)
                    if new not in reachable:
                        unseen.add(new)
                        reachable.add(new)
            new = unseen
        return sum(map(int, reachable))


if __name__ == "__main__":
    Day05().run()
