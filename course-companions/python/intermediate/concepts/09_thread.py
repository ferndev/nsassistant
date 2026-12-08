from concurrent.futures import ThreadPoolExecutor

def double(value):
    return value * 2

with ThreadPoolExecutor(max_workers=2) as pool:
    doubled = list(pool.map(double, [3, 1, 2]))
print(doubled)
