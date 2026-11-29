# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Implementation Summary

I implemented both algorithms in `unit7_sorting.py` and compared their behavior on identical datasets.

- **Bubble Sort:** I implemented the iterative nested-loop version with a swapped-flag early-exit optimization. I documented why the nested loops lead to O(n²) worst-case behavior — the outer loop can make up to n passes while the inner loop compares adjacent pairs, so doubling the dataset roughly quadruples the comparisons.
- **Merge Sort:** I implemented the recursive divide-and-conquer version, splitting the list at the midpoint, sorting each half recursively, and merging them with a dedicated `merge()` helper. I documented why O(log n) split levels combined with O(n) merging work per level yield O(n log n) in all cases.
- **Stability:** I used `<=` in the merge step so equal values keep their original relative order, making Merge Sort stable.
- **Dataset testing:** I tested both algorithms on an unsorted 8-value dataset and a partially sorted dataset, verifying both produce identical sorted output.
- **Edge cases:** I tested five edge cases: an empty list, a single-element list, an already-sorted list, a reverse-sorted list (Bubble Sort's O(n²) worst case), and a list with duplicate values.

## Discussion Board Reflection

Completing this assignment strengthened my ability to implement recursive algorithms and reason about time complexity. I learned how Merge Sort's divide-and-conquer strategy — splitting the list in half, recursively sorting each half, and merging the sorted results — produces O(n log n) performance by doing O(n) merging work across O(log n) split levels. I also learned why Bubble Sort's nested loops lead to O(n²) behavior, and how a swapped-flag optimization improves its best case to O(n) on already-sorted data. The main challenge I encountered was understanding how the recursion in Merge Sort terminates and how the merge step combines the halves; I overcame it by tracing small examples by hand and clearly labeling the base case and merge logic in my comments. Comparing the two: Bubble Sort is simple, in-place, and fine for tiny or nearly sorted datasets, but its quadratic worst case makes it impractical at scale. Merge Sort is guaranteed O(n log n) in all cases, stable, and parallelizable, making it the right choice for large datasets — at the cost of O(n) extra memory for the merging process.