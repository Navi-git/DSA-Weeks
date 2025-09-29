# Count the number of swaps made while bubble sort.

def swaps_in_bubble(arr):
    n = len(arr)
    swaps = 0 
    for i in range(n-1):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swaps+=1
    return swaps,arr

arr = [1000,100,80,28,55]
print(f"The number of swaps in bubble sorted array is ",swaps_in_bubble(arr)[0])
print("bubble sorted array is ", arr)
