def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key 
        print(f"Pass {i}: {arr}")

    return arr



nums = [5, 3, 8, 4, 2]
print("Before:", nums)
sorted_nums = insertion_sort(nums)
print("After: ", sorted_nums)