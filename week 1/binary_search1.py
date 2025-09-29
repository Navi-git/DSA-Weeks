# Binary search an array for a given target

def binary_search(arr, target):
    low, high = 0 , len(arr)-1
    while low<=high:
        mid = (low+high)//2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid-1
    return -1

arr = [2, 3, 4, 5, 7, 9]
target = 9
print(f"The index of given target {target} is", binary_search(arr, target))