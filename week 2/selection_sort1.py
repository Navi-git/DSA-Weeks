# Selection sort. by swapping in ascending order

def selection_sort(arr):
    n = len(arr)
    for i in range(n-1):
        min_index=i
        for j in range(i+1,n):
            if  arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

arr = [3,53,98,100,23]
print("Selection sort: ", selection_sort(arr))

"""
Go through the array to find the lowest value.
Move the lowest value to the front of the unsorted part of the array.
Go through the array again as many times as there are values in the array.

"""