"""
Empirical benchmarking for deterministic and randomized Quicksort.
"""

import time
import random
from typing import List, Callable, Dict

from deterministic import quicksort
from randomized import randomized_quicksort


SortFunc = Callable[[List[int]], List[int]]


def generate_inputs(n: int) -> Dict[str, List[int]]:
    base = list(range(n))
    inputs = {
        "sorted": base[:],
        "reverse": list(reversed(base)),
        "random": base[:],
    }
    random.shuffle(inputs["random"])
    return inputs


def time_once(func: SortFunc, arr: List[int]) -> float:
    data = arr[:]  
    start = time.perf_counter()
    _ = func(data)
    end = time.perf_counter()
    return end - start


def benchmark(sizes=None, trials: int = 5) -> None:
    if sizes is None:
        sizes = [1_000, 5_000, 10_000, 20_000]

    algorithms: Dict[str, SortFunc] = {
        "deterministic": quicksort,
        "randomized": randomized_quicksort,
    }

    header = f"{'algorithm':<14}{'n':>8}{'input_type':>15}{'avg_ms':>12}{'min_ms':>12}{'max_ms':>12}"
    print(header)
    print("-" * len(header))

    for n in sizes:
        base_inputs = generate_inputs(n)

        for algo_name, algo_func in algorithms.items():
            for input_type, arr in base_inputs.items():
                times = [
                    time_once(algo_func, arr) * 1000.0  # ms
                    for _ in range(trials)
                ]
                avg_ms = sum(times) / len(times)
                min_ms = min(times)
                max_ms = max(times)

                print(
                    f"{algo_name:<14}{n:>8}{input_type:>15}"
                    f"{avg_ms:12.3f}{min_ms:12.3f}{max_ms:12.3f}"
                )


if __name__ == "__main__":
    benchmark()
