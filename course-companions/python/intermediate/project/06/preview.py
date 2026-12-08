from contextlib import closing
from itertools import islice
from pathlib import Path
from report import read_results

with closing(read_results(Path("marks.csv"))) as results:
    for result in islice(results, 2):
        print(result)
