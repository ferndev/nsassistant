results = [
    {"grade": 10, "subject": "Maths", "mark": 60},
    {"grade": 12, "subject": "Maths", "mark": 90},
    {"grade": 10, "subject": "Maths", "mark": 80},
]
totals = {}
for row in results:
    grade = row["grade"]
    total, count = totals.get(grade, (0, 0))
    totals[grade] = (total + row["mark"], count + 1)
print({grade: total / count for grade, (total, count) in totals.items()})
