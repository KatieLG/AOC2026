import re
from dataclasses import dataclass
from typing import Callable

from models.aoc_solution import AOCSolution, Dataset, Part


@dataclass
class Instruction:
    output: str
    inputs: tuple[str, ...]
    formula: Callable[..., complex]

    def __repr__(self) -> str:
        return f"Instruction(output={self.output}, inputs={self.inputs})"


class Day07(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: "10185,13797", Dataset.DATA: "18890,14567"},
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: None},
    }

    @property
    def parsed_data(self) -> list[str]:
        """Parse and return the input data."""
        return self.data.splitlines()

    def __post_init__(self) -> None:
        """Iterate over instructions and add all the maths formulas that would produce the output node"""
        self.instructions: list[Instruction] = []
        self.positions: dict[str, complex] = {}

        for row in self.data.splitlines():
            if match := re.match(r"(\w+) is at ([-+]?\d+),([-+]?\d+)", row):
                self.positions[match[1]] = complex(int(match[2]), int(match[3]))
            elif match := re.match(r"(\w+) is ([-+]?\d+),([-+]?\d+) from (\w+)", row):
                a, dx, dy, b = match[1], int(match[2]), int(match[3]), match[4]
                offset = complex(dx, dy)
                self.instructions.extend(
                    [
                        Instruction(a, (b,), formula=lambda b, offset=offset: offset + b),
                        Instruction(b, (a,), formula=lambda a, offset=offset: a - offset),
                    ]
                )
            elif match := re.match(r"(\w+) is between (\w+) and (\w+)", row):
                a, b, c = match[1], match[2], match[3]
                self.instructions.extend(
                    [
                        Instruction(a, (b, c), formula=lambda b, c: (b + c) / 2),
                        Instruction(b, (a, c), formula=lambda a, c: 2 * a - c),
                        Instruction(c, (a, b), formula=lambda a, b: 2 * a - b),
                    ]
                )

    def find(self, item: str) -> complex:
        """Repeatedly iterate through instructions calculating positions until item is found"""
        changed = True
        while item not in self.positions and changed:
            changed = False
            for instruction in self.instructions:
                inputs = instruction.inputs
                if instruction.output not in self.positions and all(
                    i in self.positions for i in inputs
                ):
                    changed = True
                    params = [self.positions[i] for i in inputs]
                    self.positions[instruction.output] = instruction.formula(*params)

        if item not in self.positions:
            raise ValueError("Item cannot be found")
        return self.positions[item]

    def part_one(self) -> str:
        """Solve part one."""
        position = self.find("SHOVEL")
        return f"{int(position.real)},{int(position.imag)}"

    def part_two(self) -> str | None:
        """Solve part two."""
        if self.sample:
            return None

        return None
            
        position = self.find("X")
        return f"{int(position.real)},{int(position.imag)}"


if __name__ == "__main__":
    Day07().run()
