import sys
from abc import ABC, abstractmethod
from enum import StrEnum
from pathlib import Path


class Dataset(StrEnum):
    SAMPLE = "sample"
    DATA = "data"


class Part(StrEnum):
    PART_ONE = "part_one"
    PART_TWO = "part_two"


class AOCSolution(ABC):
    EXPECTED: dict[Part, dict[Dataset, str | int | None]] = {}

    def __init__(self) -> None:
        self.day = int(self.__class__.__name__.replace("Day", ""))
        self.root = Path(__file__).parent.parent.parent
        self.data = ""
        self.sample = False

    def filename(self, dataset: Dataset, part: Part, folder: str) -> str:
        """Check if there is an extra sample set for part 2 and form filename"""
        if dataset == Dataset.DATA:
            return "data"
        if part == Part.PART_TWO and Path(self.root, f"{folder}/sample_part2.txt").exists():
            return "sample_part2"
        return "sample"

    def set_data(self, dataset: Dataset, part: Part) -> None:
        folder = f"data/day_{self.day:02d}"
        filename = self.filename(dataset, part, folder)
        self.sample = dataset == Dataset.SAMPLE
        self.data = Path(self.root, f"{folder}/{filename}.txt").read_text(encoding="utf-8")
        self.__post_init__()

    def __post_init__(self) -> None:
        """Optional post-init code"""
        return

    @abstractmethod
    def part_one(self) -> int | str | None: ...

    @abstractmethod
    def part_two(self) -> int | str | None: ...

    def _check_result(self, part: Part, result: int | str, dataset: Dataset) -> str:
        expected = self.EXPECTED.get(part, {}).get(dataset)
        if expected is None:
            return ""
        if result == expected:
            return " ✓"
        return f" ✗ (expected {expected})"

    def run(self) -> None:
        iterable = [Dataset.SAMPLE] if "--sample" in sys.argv else Dataset
        for dataset in iterable:
            print(dataset.value.capitalize())
            for part in Part:
                self.set_data(dataset, part)
                result = getattr(self, part)()
                status = self._check_result(part, result, dataset)
                print(f"{part}: {result}{status}")
