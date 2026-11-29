"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Work on a copy so the caller's original list is not modified.
    result = list(lst)
    n = len(result)

    # WHY BUBBLE SORT IS O(n^2):
    # The outer loop may need up to n passes, and the inner loop
    # compares adjacent pairs within each pass. That nested-loop
    # structure means roughly n * n comparisons in the worst case
    # (a reverse-sorted list), so the work grows quadratically:
    # doubling the dataset quadruples the comparisons.
    for i in range(n - 1):
        swapped = False
        # After pass i, the last i elements are already in their
        # final positions, so the inner loop can skip them.
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                # Adjacent pair is out of order -> swap them.
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        # Optimization: if a full pass makes no swaps, the list is
        # already sorted and we can stop early. This makes bubble
        # sort O(n) in the BEST case (already sorted input), but the
        # worst case remains O(n^2).
        if not swapped:
            break

    return result


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # BASE CASE: a list of 0 or 1 elements is already sorted.
    # This is what stops the recursion.
    if len(lst) <= 1:
        return list(lst)

    # DIVIDE: split the list into two halves. Each recursive call
    # halves the problem size, giving log n levels of division.
    mid = len(lst) // 2
    left_half = merge_sort(lst[:mid])
    right_half = merge_sort(lst[mid:])

    # CONQUER: merge the two sorted halves into one sorted list.
    # WHY MERGE SORT IS O(n log n):
    # There are O(log n) levels of splitting, and merging at each
    # level touches every element once (O(n) work per level), so the
    # total is O(n log n) in ALL cases -- best, average, and worst.
    return merge(left_half, right_half)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    merged = []
    i = 0  # pointer into the left list
    j = 0  # pointer into the right list

    # Both halves are already sorted, so the smallest remaining
    # value is always at one of the two front positions. Compare
    # the front values and advance the pointer of the list whose
    # value was taken. Using <= keeps the merge STABLE: equal
    # values keep their original relative order.
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # One of the lists is now exhausted. Append whatever remains
    # from the other list -- those values are already sorted and
    # all larger than everything placed so far.
    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")
    # (TODO completed below: 8-value unsorted dataset tested with both algorithms)

    # An unsorted list of streaming ratings (out of 10) for testing.
    dataset1 = [64, 25, 90, 12, 87, 33, 5, 71]
    print(f"Original dataset:        {dataset1}")

    bubble_result1 = bubble_sort(dataset1)
    merge_result1 = merge_sort(dataset1)
    print(f"Bubble Sort result:      {bubble_result1}")
    print(f"Merge Sort result:       {merge_result1}")

    # Both algorithms must agree: they sort the same data, just with
    # very different amounts of work (O(n^2) vs O(n log n)).
    print(f"Results match:           {bubble_result1 == merge_result1}")
    print("Observation: both produced identical sorted output, but Bubble Sort")
    print("did far more comparisons (quadratic) than Merge Sort (n log n).")

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")
    # (TODO completed below: a second, partially sorted dataset)

    # A PARTIALLY SORTED dataset, like content lists that are already
    # mostly ordered by popularity with a few new items out of place.
    dataset2 = [3, 10, 15, 22, 8, 30, 41, 55]
    print(f"Original dataset:        {dataset2}")

    bubble_result2 = bubble_sort(dataset2)
    merge_result2 = merge_sort(dataset2)
    print(f"Bubble Sort result:      {bubble_result2}")
    print(f"Merge Sort result:       {merge_result2}")
    print(f"Results match:           {bubble_result2 == merge_result2}")
    print("Observation: on partially sorted data Bubble Sort's early-exit")
    print("optimization helps it finish in fewer passes, but its worst case")
    print("is still O(n^2). Merge Sort's O(n log n) guarantee is unchanged.")
    print("This matters at scale: for 1,000,000 items, n log n is ~20 million")
    print("operations while n^2 is ~1 trillion -- a difference of minutes vs. days.")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")
    # (TODO completed below: five edge cases tested with both algorithms)

    # EDGE CASE 1: Empty list.
    # Bubble Sort's loops never execute (n = 0), and Merge Sort hits
    # its base case immediately. Both safely return an empty list.
    print("\nEdge case 1 - Empty list:")
    print(f"  Bubble Sort: {bubble_sort([])}")
    print(f"  Merge Sort:  {merge_sort([])}")
    print("  Explanation: no elements to compare; base case / empty loops handle it safely.")

    # EDGE CASE 2: Single-element list.
    # Already sorted by definition; both algorithms return it unchanged.
    print("\nEdge case 2 - Single-element list:")
    print(f"  Bubble Sort: {bubble_sort([42])}")
    print(f"  Merge Sort:  {merge_sort([42])}")
    print("  Explanation: one element is trivially sorted; recursion terminates instantly.")

    # EDGE CASE 3: Already sorted list.
    # Bubble Sort benefits from the swapped-flag optimization: one
    # pass with no swaps, then it stops (best case O(n)).
    # Merge Sort still splits and merges completely -- it always does
    # the same O(n log n) work regardless of input order.
    print("\nEdge case 3 - Already sorted list:")
    sorted_input = [1, 2, 3, 4, 5, 6, 7, 8]
    print(f"  Input:       {sorted_input}")
    print(f"  Bubble Sort: {bubble_sort(sorted_input)}  (early exit after 1 pass)")
    print(f"  Merge Sort:  {merge_sort(sorted_input)}  (full divide-and-merge)")
    print("  Explanation: Bubble Sort's best case is O(n); Merge Sort is always O(n log n).")

    # EDGE CASE 4: Reverse-sorted list (the worst case for Bubble Sort).
    # Every adjacent pair is out of order, so Bubble Sort performs its
    # full O(n^2) comparison count. Merge Sort is unaffected.
    print("\nEdge case 4 - Reverse-sorted list (Bubble Sort's worst case):")
    reverse_input = [9, 8, 7, 6, 5, 4, 3, 2]
    print(f"  Input:       {reverse_input}")
    print(f"  Bubble Sort: {bubble_sort(reverse_input)}  (maximum swaps: O(n^2) work)")
    print(f"  Merge Sort:  {merge_sort(reverse_input)}  (still O(n log n))")
    print("  Explanation: this input maximizes Bubble Sort's comparisons; Merge Sort ignores ordering.")

    # EDGE CASE 5: List with duplicate values.
    # Both algorithms handle duplicates correctly. Merge Sort's merge
    # step (using <=) is STABLE: equal values keep their original
    # relative order, which matters when sorting records by a field
    # that can tie, such as identical content ratings.
    print("\nEdge case 5 - List with duplicate values:")
    dup_input = [5, 3, 5, 1, 3, 5]
    print(f"  Input:       {dup_input}")
    print(f"  Bubble Sort: {bubble_sort(dup_input)}")
    print(f"  Merge Sort:  {merge_sort(dup_input)}")
    print("  Explanation: duplicates are preserved and sorted correctly; Merge Sort's <= comparison keeps it stable.")

    # SUMMARY
    print("\n=== SUMMARY ===")
    print("Bubble Sort: simple to write, O(n^2) worst case, O(n) best case on sorted data.")
    print("Merge Sort:  recursive divide-and-conquer, guaranteed O(n log n), stable,")
    print("             and parallelizable -- the right choice for large datasets.")
    print("Trade-off:   Merge Sort uses O(n) extra memory for merging; Bubble Sort sorts in place.")


if __name__ == "__main__":
    main()