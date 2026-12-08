from dataclasses import dataclass

@dataclass(frozen=True)
class Result:
    grade: int
    mark: int

    def __post_init__(self):
        if not 1 <= self.grade <= 12:
            raise ValueError("grade must be from 1 to 12")
        if not 0 <= self.mark <= 100:
            raise ValueError("mark must be from 0 to 100")

def parse_result(row: dict[str, str]) -> Result:
    return Result(grade=int(row["grade"]), mark=int(row["mark"]))


import csv
from collections.abc import Iterable, Iterator
from pathlib import Path

def read_results(path: Path) -> Iterator[Result]:
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        if not {"grade", "mark"} <= set(reader.fieldnames or ()):
            raise ValueError("CSV must have grade and mark columns")
        for row in reader:
            try:
                yield parse_result(row)
            except (KeyError, TypeError, ValueError) as error:
                raise ValueError(f"Invalid result near line {reader.line_num}") from error

def averages(results: Iterable[Result]) -> dict[int, float]:
    totals: dict[int, tuple[int, int]] = {}
    for result in results:
        total, count = totals.get(result.grade, (0, 0))
        totals[result.grade] = total + result.mark, count + 1
    return {grade: total / count for grade, (total, count) in totals.items()}

import argparse

def main():
    parser = argparse.ArgumentParser(description="Average marks by grade")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        report = averages(read_results(args.file))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))

    if not report:
        print("No results.")
    for grade, average in sorted(report.items()):
        print(f"Grade {grade}: {average:.1f}")

if __name__ == "__main__":
    main()
