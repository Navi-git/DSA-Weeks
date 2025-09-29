# sort the given array using bubble sort method.
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j] > arr[j+1]:
                arr[j] , arr[j+1] = arr[j+1] , arr[j]
    return arr


array = []
print("Enter the 5 elements for array:/n")
for i in range(5):
    array.append(int(input("")))
print("Bubble sorted array: ", bubble_sort(array))

"""
Go through the array, one value at a time.
For each value, compare the value with the next value.
If the value is higher than the next one, swap the values so that the highest value comes last.
Go through the array as many times as there are values in the array.

"""
