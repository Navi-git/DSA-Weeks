# Find Max Element using Linear Scan

def max_in_array(arr):
    maximum = arr[0]
    for num in arr:
        if num > maximum:
            maximum = num
    return maximum

arr = [32,52,79,98,44]
print("Maximum value in array is ",max_in_array(arr))