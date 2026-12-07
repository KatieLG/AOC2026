from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Self

from models.aoc_solution import AOCSolution, Dataset, Part


@dataclass
class Vector:
    x: int | float
    y: int | float

    def __add__(self, other: Vector) -> Vector:
        return Vector(self.x + other.x, self.y + other.y)

    def __iadd__(self, other: Vector) -> Self:
        self.x += other.x
        self.y += other.y
        return self

    def __sub__(self, other: Vector) -> Vector:
        return Vector(self.x - other.x, self.y - other.y)

    def pretty(self) -> str:
        a, b = self.x, self.y
        if a % 1 == 0:
            a = int(a)
        if b % 1 == 0:
            b = int(b)
        return f"{a},{b}"


@dataclass
class Instruction:
    name: str
    coords: Vector | None = None
    relative_to: str | None = None
    between: tuple[str, str] | None = None
    position: Vector | None = None


class Day07(AOCSolution):
    EXPECTED = {
        Part.PART_ONE: {Dataset.SAMPLE: "10185,13797", Dataset.DATA: None},
        Part.PART_TWO: {Dataset.SAMPLE: None, Dataset.DATA: None},
    }

    @property
    def parsed_data(self) -> dict[str, Instruction]:
        """Parse and return the input data."""
        instructions: dict[str, Instruction] = {}
        for row in self.data.splitlines():
            if match := re.match(r"(\w+) is at ([-+]?\d+),([-+]?\d+)", row):
                instructions[match.group(1)] = Instruction(
                    name=match.group(1),
                    coords=Vector(int(match.group(2)), int(match.group(3))),
                    position=Vector(int(match.group(2)), int(match.group(3))),
                )
            elif match := re.match(r"(\w+) is ([-+]?\d+),([-+]?\d+) from (\w+)", row):
                instructions[match.group(1)] = Instruction(
                    name=match.group(1),
                    coords=Vector(int(match.group(2)), int(match.group(3))),
                    relative_to=match.group(4),
                )
            elif match := re.match(r"(\w+) is between (\w+) and (\w+)", row):
                instructions[match.group(1)] = Instruction(
                    name=match.group(1),
                    between=(match.group(2), match.group(3)),
                )
        return instructions

    def __post_init__(self) -> None:
        self.instructions = self.parsed_data

    def resolve_position(self, name: str) -> None:
        """Determine and assign the position of a named coordinate through its relations"""
        instruction = self.instructions[name]
        if instruction.position:
            return

        if instruction.between:
            a, b = instruction.between
            c1, c2 = self.instructions[a], self.instructions[b]
            if not c1.position:
                self.resolve_position(c1.name)
            if not c2.position:
                self.resolve_position(c2.name)
            if c1.position and c2.position:
                x = (c1.position.x + c2.position.x) / 2
                y = (c1.position.y + c2.position.y) / 2
                instruction.position = Vector(x, y)
                print(
                    f"Resolved {instruction.name} between {c1.name} and {c2.name} at {instruction.position}"
                )
            return

        if instruction.relative_to:
            c = self.instructions[instruction.relative_to]
            if not c.position:
                self.resolve_position(c.name)
            if c.position and instruction.coords:
                instruction.position = c.position + instruction.coords
                print(
                    f"Resolved {instruction.name} as {c.name} + {instruction.coords} = {instruction.position}"
                )
            return

    def part_one(self) -> str:
        """Solve part one."""
        self.resolve_position("SHOVEL")
        if not (pos := self.instructions["SHOVEL"].position):
            raise SystemError("coord not resolved")
        return pos.pretty()

    def part_two(self) -> int:
        """Solve part two."""
        pass


if __name__ == "__main__":
    Day07().run()
