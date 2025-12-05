def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):  # Outer loop for each pass
        swapped = False
        for j in range(0, n - i - 1):  # Inner loop to compare adjacent pairs
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]  # Swap
                swapped = True
        if not swapped:  # Optimization: stop early if already sorted
            break
    return arr

nums = [5, 3, 8, 4, 2]
print("Before:", nums)
sorted_nums = bubble_sort(nums)
print("After: ", sorted_nums)
