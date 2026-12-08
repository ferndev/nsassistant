import statistics

marks = [60, 80]
result = statistics.mean(marks)
with open("practice-result.txt", "w", encoding="utf-8") as output:
    output.write(f"Average: {result}\n")

with open("practice-result.txt", "r", encoding="utf-8") as source:
    print(source.read().strip())
