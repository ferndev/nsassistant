def as_mark(text):
    mark = int(text)
    if not 0 <= mark <= 100:
        raise ValueError("Mark is outside 0 to 100")
    return mark

for text in ("60", "absent", "105"):
    try:
        print(as_mark(text))
    except ValueError as error:
        print(f"Problem with {text}: {error}")
