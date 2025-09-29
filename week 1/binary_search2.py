def binary_search_rec(arr, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search_rec(arr, target, low, mid - 1)
    else:
        return binary_search_rec(arr, target, mid + 1, high)

arr = [1,2,3,5,7,8]
print("Output is ",binary_search_rec(arr,5,0,len(arr)-1))