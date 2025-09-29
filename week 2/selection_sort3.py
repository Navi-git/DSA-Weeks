# Selection sort: kth smallest element in array
def kth_smallest_by_selection(arr:list[int], k:int) -> int:
    n = len(arr)
    for i in range(k-1):
        min_index=i
        for j in range(i+1,n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr[k-1]

arr = [32,89,42,77,29]
k = int(input("Enter the kth smallest element required: "))

print(f"The {k}th smallest element in the sorted array is: ",kth_smallest_by_selection(arr, k))
