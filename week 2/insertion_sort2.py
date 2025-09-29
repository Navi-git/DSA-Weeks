# Shifts count of the insertion sorted array.

def shifts_of_insertion(arr):
    n = len(arr)
    shifts = 0
    for i in range(1,n):
        key = arr[i]
        j = i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            shifts+=1
            j-=1
        arr[j+1] = key
    return arr, shifts

arr = [100,93,63,23,4,57]
result = shifts_of_insertion(arr)
print(f"Sorted array: {result[0]} \nNumber of shifts made in the sorted array is:{result[1]}" )
