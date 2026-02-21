
import random
from typing import List

def quicksort_randomized(arr: List[int]) -> None:
    """
    In-place randomized Quicksort using Lomuto partition scheme.
    Pivot is chosen randomly.
    """

    def partition(lo: int, hi: int) -> int:
        pivot_idx = random.randint(lo, hi)
        arr[pivot_idx], arr[hi] = arr[hi], arr[pivot_idx]

        pivot = arr[hi]
        i = lo - 1
        for j in range(lo, hi):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
        return i + 1

    def qs(lo: int, hi: int) -> None:
        while lo < hi:
            p = partition(lo, hi)
            if (p - lo) < (hi - p):
                qs(lo, p - 1)
                lo = p + 1
            else:
                qs(p + 1, hi)
                hi = p - 1

    if len(arr) > 1:
        qs(0, len(arr) - 1)


if __name__ == "__main__":
    sample = [5, 3, 8, 4, 2, 7, 1, 10]
    quicksort_randomized(sample)
    print("Sorted array (Randomized):", sample)
