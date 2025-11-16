"""
Deterministic Quicksort implementation.
"""

from typing import List, Any


def quicksort(arr: List[Any]) -> List[Any]:
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quicksort(left) + mid + quicksort(right)
