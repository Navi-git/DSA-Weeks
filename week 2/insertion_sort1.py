# Insertion sort.

def insertion_sort(arr):
    n = len(arr)
    i = 1
    while i < n:
        key = arr[i]
        j=i-1
        while j>=0 and arr[j] > key:
            arr[j+1] = arr[j]
            j-=1  
        arr[j+1] = key
        i += 1
    return arr

arr = [4,5,2,78,11,1]
print("Insertion sorted array is: ",insertion_sort(arr))

"""
The algorithm takes one value at a time from the unsorted part of the array and
puts it into the right place in the sorted part of the array, until the array is sorted.

Take the first value from the unsorted part of the array.
Move the value into the correct place in the sorted part of the array.
Go through the unsorted part of the array again as many times as there are values.

"""