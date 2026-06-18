# 📘 Assignment: Sorting & Searching Algorithms

## 🎯 Objective

Implement and compare classic sorting and searching algorithms in Python, analyze their time complexity, and benchmark their real-world performance on datasets of different sizes.

## 📝 Tasks

### 🛠️ Implement Sorting Algorithms

#### Description
Write two sorting algorithms from scratch: **Bubble Sort** and **Merge Sort**. Both should accept a list of integers and return a new sorted list.

#### Requirements
Completed program should:

- Implement a `bubble_sort(lst)` function that sorts using the bubble sort algorithm
- Implement a `merge_sort(lst)` function that sorts using the merge sort algorithm (recursive)
- Both functions must return a new sorted list without modifying the original
- Produce correct results for an empty list, a single-element list, and a list with duplicate values

Example:
```python
bubble_sort([5, 2, 8, 1, 3])  # → [1, 2, 3, 5, 8]
merge_sort([5, 2, 8, 1, 3])   # → [1, 2, 3, 5, 8]
```


### 🛠️ Implement Binary Search

#### Description
Write a **Binary Search** function that efficiently locates a target value in a sorted list.

#### Requirements
Completed program should:

- Implement a `binary_search(lst, target)` function using an iterative approach
- Return the index of `target` in the list if found
- Return `-1` if the target is not present
- Only work correctly on a pre-sorted list (no need to sort inside the function)

Example:
```python
binary_search([1, 2, 3, 5, 8], 5)   # → 3
binary_search([1, 2, 3, 5, 8], 99)  # → -1
```


### 🛠️ Benchmark and Compare Performance

#### Description
Use Python's `time` module to measure and compare how long each sorting algorithm takes on datasets of increasing size. Analyze the results and explain what you observe.

#### Requirements
Completed program should:

- Generate random integer lists of sizes `100`, `1000`, and `10000` using the `random` module
- Time `bubble_sort`, `merge_sort`, and Python's built-in `sorted()` on each list size
- Print a formatted results table showing algorithm name, list size, and elapsed time in milliseconds
- Include a comment in the code explaining which algorithm performed best and why, based on the output
