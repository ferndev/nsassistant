row = {"grade": 10, "mark": 60}
totals = {}
grade = row["grade"]
print(totals.get(grade, 0), totals)
totals[grade] = totals.get(grade, 0) + row["mark"]
print(totals)
