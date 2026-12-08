def average(marks):
    if len(marks) == 0:
        return None
    return sum(marks) / len(marks)

marks = []
while True:
    raw = input("Mark (blank to finish): ").strip()
    if raw == "":
        break
    try:
        mark = int(raw)
    except ValueError:
        print("Please enter a whole number.")
        continue
    if not 0 <= mark <= 100:
        print("Use a mark from 0 to 100.")
        continue
    marks.append(mark)

result = average(marks)
if result is None:
    print("No marks entered.")
else:
    print(f"Average: {result:.1f}")
