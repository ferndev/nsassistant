from contextlib import closing

def pages():
    try:
        yield "first page"
        yield "second page"
    finally:
        print("Cleaning up")

with closing(pages()) as preview:
    print(next(preview))
print("Preview finished")
