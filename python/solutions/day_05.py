import itertools
import re

from models.aoc_solution import AOCSolution, Dataset, Part


class Day05(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: 4268, Dataset.DATA: 14502},
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: None},
    }

    @property
    def parsed_data(self) -> list[str]:
        """Parse and return the input data."""
        return self.data.split()

    def action(self, number: str, button: str) -> str:
        """Apply the button press"""
        if m := re.match(r"\[(\d)\]", button):
            number += m.group(1)
        elif m := re.match(r"\[\*(\d)\]", button):
            number = f"{int(number) * int(m.group(1))}"
        elif m := re.match(r"\[\/(\d)\]", button):
            number = f"{int(int(number) / int(m.group(1)))}"
        elif m := re.match(r"\[(\d)\->(\d)\]", button):
            number = number.replace(m.group(1), m.group(2))
        elif button == "[bksp]":
            number = number[:-1] or "0"
        elif button == "[oct]":
            number = oct(int(number))[2:]
        return number

    def part_one(self) -> int:
        """Solve part one."""
        options = set()
        for group in itertools.product(*[self.parsed_data] * 3):
            number = "0"
            for button in group:
                number = self.action(number, button)
            options.add(int(number))
        return sum(options)

    def part_two(self) -> int:
        """Solve part two."""
        pass


if __name__ == "__main__":
    Day05().run()
