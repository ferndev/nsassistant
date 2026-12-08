def average(marks):
    if len(marks) == 0:
        return None
    total = 0
    for mark in marks:
        total += mark
    return total / len(marks)

print(average([60, 80]))
print(average([0]))
print(average([]))
