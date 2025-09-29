# Early exit optimization for bubble sort.

def optimized_bubble(arr):
    n = len(arr)
    for i in range(n-1):
        swapped = False
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swapped = True
        if not swapped:
            break
    return arr

my_array = [7, 3, 9, 12, 11]
print(optimized_bubble(my_array))
