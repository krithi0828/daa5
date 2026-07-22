import random

# Global comparison counter for Divide and Conquer
comparison_count = 0


def min_max_dc(arr, low, high):
    global comparison_count

    # Base case: One element
    if low == high:
        return arr[low], arr[low]

    # Base case: Two elements
    if high == low + 1:
        comparison_count += 1

        if arr[low] < arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]

    # Divide
    mid = (low + high) // 2

    # Solve left half
    left_min, left_max = min_max_dc(arr, low, mid)

    # Solve right half
    right_min, right_max = min_max_dc(arr, mid + 1, high)

    # Combine: Compare minimums
    comparison_count += 1
    overall_min = min(left_min, right_min)

    # Combine: Compare maximums
    comparison_count += 1
    overall_max = max(left_max, right_max)

    return overall_min, overall_max


def min_max_naive(arr):
    """
    Naive approach:
    Compare every element with current minimum and maximum.
    """

    mn = arr[0]
    mx = arr[0]
    comparisons = 0

    for x in arr[1:]:
        # Compare with minimum
        comparisons += 1
        if x < mn:
            mn = x

        # Compare with maximum
        comparisons += 1
        if x > mx:
            mx = x

    return mn, mx, comparisons


def expected_dc_comparisons(n):
    """
    Expected comparison count for the Divide and Conquer method.

    For even n:
        3n/2 - 2

    For odd n:
        3(n-1)/2
    """

    if n == 1:
        return 0

    if n % 2 == 0:
        return (3 * n // 2) - 2
    else:
        return (3 * (n - 1)) // 2


# -------------------------------------------------
# Demonstration on small array
# -------------------------------------------------

arr = [3, 1, 7, 4, 9, 2, 8, 5, 6, 0]

# Reset counter
comparison_count = 0

# Divide and Conquer
mn, mx = min_max_dc(arr, 0, len(arr) - 1)
dc_comps = comparison_count

# Naive approach
_, _, naive_comps = min_max_naive(arr)

print("Array:", arr)
print("Minimum:", mn)
print("Maximum:", mx)
print("D&C Comparisons:", dc_comps)
print("Naive Comparisons:", naive_comps)


# -------------------------------------------------
# Performance Analysis
# -------------------------------------------------

print("\nPerformance Analysis")
print("-" * 70)

print(
    f'{"Size":>8} '
    f'{"DC Comps":>12} '
    f'{"Naive Comps":>14} '
    f'{"Expected D&C":>16}'
)

print("-" * 70)

for size in [10, 100, 1000, 10000]:
    # Generate random array
    arr = [random.randint(1, 10000) for _ in range(size)]

    # Divide and Conquer
    comparison_count = 0

    mn, mx = min_max_dc(arr, 0, len(arr) - 1)

    dc_comps = comparison_count

    # Naive
    _, _, naive_comps = min_max_naive(arr)

    # Expected comparison count
    formula = expected_dc_comparisons(size)

    print(
        f'{size:>8} '
        f'{dc_comps:>12} '
        f'{naive_comps:>14} '
        f'{formula:>16}'
    )
