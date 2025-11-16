"""
Randomized Quicksort implementation.
"""

from typing import List, Any
import random


def randomized_quicksort(arr: List[Any]) -> List[Any]:
    if len(arr) <= 1:
        return arr

    pivot = random.choice(arr)
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return randomized_quicksort(left) + randomized_quicksort(right)
