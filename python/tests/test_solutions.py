from importlib import import_module
from pathlib import Path
from types import ModuleType

import pytest

from models.aoc_solution import AOCSolution, Dataset, Part

PYTHON_DIR = Path(__file__).parent.parent


def _load_modules(directory: str) -> list[ModuleType]:
    """Import every solution file that exists"""
    return [
        import_module(f"{directory}.day_{day:02d}")
        for day in range(1, 13)
        if (PYTHON_DIR / directory / f"day_{day:02d}.py").exists()
    ]


@pytest.mark.parametrize("module", _load_modules("solutions"))
@pytest.mark.parametrize("dataset", Dataset)
@pytest.mark.parametrize("part", Part)
def test_solution(module: ModuleType, dataset: Dataset, part: Part) -> None:
    day = module.__name__[-2:]
    solution: AOCSolution = getattr(module, f"Day{day}")()
    expected = solution.EXPECTED.get(part, {}).get(dataset)
    if expected is None:
        pytest.skip("No expected answer filled in yet")
    solution.set_data(dataset, part)
    assert getattr(solution, part)() == expected
