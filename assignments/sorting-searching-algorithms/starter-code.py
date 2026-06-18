import random
import time


# --- Task 1: Sorting Algorithms ---

def bubble_sort(lst):
    """Return a new sorted list using the bubble sort algorithm."""
    # TODO: Implement bubble sort
    # Hint: Repeatedly step through the list, compare adjacent elements,
    # and swap them if they are in the wrong order.
    pass


def merge_sort(lst):
    """Return a new sorted list using the merge sort algorithm (recursive)."""
    # TODO: Implement merge sort
    # Hint: Split the list in half, recursively sort each half,
    # then merge the two sorted halves back together.
    pass


# --- Task 2: Binary Search ---

def binary_search(lst, target):
    """Search for target in a sorted list. Return its index, or -1 if not found."""
    # TODO: Implement binary search (iterative)
    # Hint: Use two pointers (low, high). Check the middle element each iteration
    # and narrow the search range based on whether target is smaller or larger.
    pass


# --- Task 3: Benchmark ---

def benchmark():
    sizes = [100, 1000, 10000]

    print(f"{'Algorithm':<20} {'Size':>8} {'Time (ms)':>12}")
    print("-" * 42)

    for size in sizes:
        data = [random.randint(0, 100000) for _ in range(size)]

        # TODO: Time bubble_sort on `data` and print the result row
        # TODO: Time merge_sort on `data` and print the result row
        # TODO: Time Python's built-in sorted() on `data` and print the result row

        print()  # blank line between size groups

    # TODO: Add a comment here explaining which algorithm performed best and why


if __name__ == "__main__":
    # Quick correctness checks
    sample = [5, 2, 8, 1, 3, 9, 4, 7, 6]
    print("bubble_sort:", bubble_sort(sample))
    print("merge_sort: ", merge_sort(sample))
    print("binary_search for 7:", binary_search(sorted(sample), 7))
    print("binary_search for 99:", binary_search(sorted(sample), 99))
    print()

    benchmark()
