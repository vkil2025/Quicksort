
import time
import random
from statistics import mean
from quicksort_deterministic import quicksort_deterministic
from quicksort_randomized import quicksort_randomized

def make_data(n: int, kind: str):
    if kind == "random":
        data = list(range(n))
        random.shuffle(data)
        return data
    if kind == "sorted":
        return list(range(n))
    if kind == "reversed":
        return list(range(n, 0, -1))
    raise ValueError("Unknown kind")

def time_sort(sort_fn, data, trials=3):
    times = []
    for _ in range(trials):
        arr = data[:]
        start = time.perf_counter()
        sort_fn(arr)
        end = time.perf_counter()
        times.append((end - start) * 1000.0)
    return mean(times)

if __name__ == "__main__":
    sizes = [1000, 3000, 8000]
    kinds = ["random", "sorted", "reversed"]

    print("n,kind,deterministic_ms,randomized_ms")
    for n in sizes:
        for kind in kinds:
            data = make_data(n, kind)
            det_ms = time_sort(quicksort_deterministic, data)
            rnd_ms = time_sort(quicksort_randomized, data)
            print(f"{n},{kind},{det_ms:.2f},{rnd_ms:.2f}")
