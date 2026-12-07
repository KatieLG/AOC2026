import re
from dataclasses import dataclass
from typing import Callable

from sympy import Symbol, linsolve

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
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: "10034,12343"},
    }

    @property
    def parsed_data(self) -> list[str]:
        """Parse and return the input data."""
        return self.data.splitlines()

    def __post_init__(self) -> None:
        """Iterate over instructions and add all the maths formulas that would produce the output node"""
        self.instructions: list[Instruction] = []
        self.positions: dict[str, complex] = {}
        self.symbols: dict[str, tuple[Symbol, Symbol]] = {}

        for row in self.data.splitlines():
            if match := re.match(r"(\w+) is at ([-+]?\d+),([-+]?\d+)", row):
                a, dx, dy = match[1], int(match[2]), int(match[3])
                self.positions[a] = pos = complex(dx, dy)
                self.instructions.append(Instruction(a, (), formula=lambda pos=pos: pos))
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

    def solve(self) -> None:
        """Solve all instructions as a system of linear equations"""
        coefs = {instruction.output for instruction in self.instructions}
        symbols = {coef: Symbol(coef) for coef in coefs}
        unknowns = list(symbols.values())

        equations = [
            symbols[eq.output] - eq.formula(*(symbols[i] for i in eq.inputs))
            for eq in self.instructions
        ]

        (values,) = linsolve(equations, unknowns)
        for name, v in zip(unknowns, values, strict=False):
            # skip unsolved locations from garbage instructions
            if v.is_number:
                self.positions[str(name)] = complex(v)

    def find(self, item: str) -> str:
        """Solve and find the position of the given location"""
        self.solve()
        if item not in self.positions:
            raise ValueError(f"Unable to solve system for {item}")
        position = self.positions[item]
        return f"{int(position.real)},{int(position.imag)}"

    def part_one(self) -> str:
        """Solve part one."""
        return self.find("SHOVEL")

    def part_two(self) -> str | None:
        """Solve part two."""
        if self.sample:
            return None
        return self.find("X")


if __name__ == "__main__":
    Day07().run()
