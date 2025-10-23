"""
Insertion Sort Algorithm for Monotonically Decreasing Order.

This implementation modifies the standard Insertion Sort (Chapter 2, Introduction
to Algorithms) to sort elements from largest to smallest.
"""

def insertion_sort_decreasing(arr):
    """
    Sorts an array 'arr' in monotonically decreasing order (Z to A, or largest to smallest).
    Time Complexity: O(n^2) (Worst and Average Case)
    Space Complexity: O(1) (In-place sort)
    Parameters:
    arr (list): The list of comparable elements to be sorted.

    The algorithm works by iterating from the second element (arr[1]). 
    For each element (the 'key'), it compares the key with elements to its 
    left. If an element to the left is *smaller* than the key, it is shifted 
    to the right to make space for the key, ensuring the sorted subarray 
    remains in decreasing order.
    """
    n = len(arr)
    # Start loop from the second element (index 1) up to the last element
    for i in range(1, n):
        # The element to be inserted into the sorted subarray arr[0..i-1]
        key = arr[i]
        
        # Start scanning elements to the left of the key
        j = i - 1

        # Move elements of arr[0..i-1], that are *smaller* than key, 
        # one position ahead of their current position.
        # This is the critical change for decreasing order: use arr[j] < key
        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j] # Shift smaller element to the right
            j = j - 1           # Move to the next element on the left

        # Insert the key into its correct position
        arr[j + 1] = key

# --- Example Usage and Verification ---

# Test array
data = [31, 41, 59, 26, 53, 5, 2]
print(f"Original Array: {data}")

# Apply the sorting algorithm
insertion_sort_decreasing(data)

# Print the sorted array
print(f"Sorted Array (Decreasing): {data}")
# Expected output: [59, 53, 41, 31, 26, 5, 2]
