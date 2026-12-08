class Result:
    def __init__(self, grade, mark):
        self.grade = grade
        self.mark = mark

first = Result(10, 60)
second = Result(10, 80)
print(first.mark, second.mark)
