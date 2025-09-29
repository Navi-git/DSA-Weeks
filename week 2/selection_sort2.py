# Selection sort. by swapping in descending order.

def selection_sort_desc(arr):
    n = len(arr)
    for i in range(n-1):
        max_index = i
        for j in range(i+1,n):
            if arr[j] > arr[max_index]:
                max_index = j
        arr[i], arr[max_index] =  arr[max_index], arr[i]
    print("selection sorted array in descending order: ", arr)

selection_sort_desc([23,89,53,29,65])
