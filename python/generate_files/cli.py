from datetime import datetime
from pathlib import Path

import typer
from aocd import get_data, get_puzzle

app = typer.Typer(
    help="Generate Advent of Code solution files",
    context_settings={"help_option_names": ["-h", "--help"]},
)

YEAR = 2026
LAST_DAY = 12
ROOT_DIR = Path(__file__).parent.parent.parent
SOLUTION_DIR = ROOT_DIR / "python" / "solutions"
DATA_DIR = ROOT_DIR / "data"

SOLUTION_TEMPLATE = '''from models.aoc_solution import AOCSolution, Dataset, Part


class Day{day_padded}(AOCSolution):
    EXPECTED = {{
        Part.PART_ONE: {{Dataset.SAMPLE: {answer_a}, Dataset.DATA: None}},
        Part.PART_TWO: {{Dataset.SAMPLE: {answer_b}, Dataset.DATA: None}},
    }}

    @property
    def parsed_data(self) -> list[str]:
        """Parse and return the input data."""
        return self.data.splitlines()

    def part_one(self) -> int:
        """Solve part one."""
        pass

    def part_two(self) -> int:
        """Solve part two."""
        pass


if __name__ == "__main__":
    Day{day_padded}().run()
'''


def answer_literal(answer: str | None) -> str:
    """Python source for an answer: a number stays a number, text is quoted."""
    if answer is None:
        return "None"
    answer = str(answer).strip()
    if answer.lstrip("-").isdigit():
        return str(int(answer))
    return repr(answer)


def create_solution_file(day: int, answer_a: str | None, answer_b: str | None) -> None:
    """Create the solution for the day."""
    day_padded = f"{day:02d}"
    solution_file_path = SOLUTION_DIR / f"day_{day_padded}.py"

    if solution_file_path.exists():
        typer.echo(f"Solution file already exists: {solution_file_path}")
        return

    solution_file_path.write_text(
        SOLUTION_TEMPLATE.format(
            day_padded=day_padded,
            answer_a=answer_literal(answer_a),
            answer_b=answer_literal(answer_b),
        ),
        encoding="utf-8",
    )
    typer.echo(f"Created solution file: {solution_file_path}")


def fetch_puzzle_data(day: int, year: int) -> tuple[str | None, str | None]:
    """Fetch and save the puzzle input and sample data. Returns (answer_a, answer_b)."""
    data_dir = DATA_DIR / f"day_{day:02d}"

    data = get_data(day=day, year=year)
    data_dir.mkdir(parents=True, exist_ok=True)

    dataset_file = data_dir / "data.txt"
    dataset_file.write_text(data, encoding="utf-8")
    typer.echo(f"Fetched puzzle data: {dataset_file}")

    puzzle = get_puzzle(day=day, year=year)
    examples = puzzle.examples

    if not examples:
        typer.echo("No sample data found")
        return None, None

    example = examples[0]
    sample_file = data_dir / "sample.txt"
    sample_file.write_text(example.input_data, encoding="utf-8")
    typer.echo(f"Fetched sample data: {sample_file}")

    return example.answer_a, example.answer_b


def default_day() -> int | None:
    """Today's day during December of the event year, capped at the last puzzle day."""
    now = datetime.now()
    if (now.year, now.month) != (YEAR, 12):
        return None
    return min(now.day, LAST_DAY)


@app.command()
def generate(
    day: int | None = typer.Option(
        default=None,
        min=1,
        max=LAST_DAY,
        help=f"Day of puzzle (defaults to today during December {YEAR})",
    ),
    year: int = typer.Option(default=YEAR, help="Year of puzzle"),
) -> None:
    """Generate solution file and fetch data for a given day."""
    day = day or default_day()
    if day is None:
        raise typer.BadParameter(f"Pass --day outside December {YEAR}", param_hint="--day")
    answer_a, answer_b = fetch_puzzle_data(day, year)
    create_solution_file(day, answer_a, answer_b)


if __name__ == "__main__":
    app()
