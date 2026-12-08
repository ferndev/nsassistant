def marks():
    print("Starting")
    yield 60
    print("Resuming")
    yield 80

values = marks()
print("Generator created")
print(next(values))
print(list(values))
print(list(values))
