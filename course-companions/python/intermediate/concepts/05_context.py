from io import StringIO

try:
    with StringIO("grade,mark\n10,60\n") as source:
        print(source.readline().strip())
        print(source.closed)
        raise ValueError("Imagine a problem while reading")
except ValueError:
    print(source.closed)
