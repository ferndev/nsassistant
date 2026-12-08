from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from report import averages, read_results

def report_for(path):
    return averages(read_results(path))

if __name__ == "__main__":
    paths = [Path("school_a.csv"), Path("school_b.csv")]
    with ThreadPoolExecutor(max_workers=2) as pool:
        for path, report in zip(paths, pool.map(report_for, paths)):
            print(path.name, report)
