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

print(parse_result({"grade": "10", "mark": "60"}))
