# Quicksort Assignment

This folder contains Python implementations of deterministic and randomized Quicksort,
along with a simple empirical benchmarking script.

## Files

- `deterministic.py`  
  Deterministic Quicksort implementation using the middle element as the pivot.

- `randomized.py`  
  Randomized Quicksort implementation that chooses a pivot uniformly at random
  from the current subarray.

- `benchmark.py`  
  Script that compares the running time of deterministic and randomized Quicksort on:
    - Sorted arrays
    - Reverse-sorted arrays
    - Random arrays

  and prints a summary table of average, minimum, and maximum running times.


## How to Run

1. Open a terminal in this directory (the one that contains `benchmark.py`,
   `deterministic.py`, and `randomized.py`).

2. Run the benchmark script:

   ```bash
   python benchmark.py
   ```

3. You should see a table printed to the terminal similar to:

   ```text
   algorithm              n     input_type      avg_ms      min_ms      max_ms
   ---------------------------------------------------------------------------
   deterministic       1000         sorted       1.234       1.100       1.400
   ...
   ```

   Each row corresponds to a specific algorithm, input size, and input type.


