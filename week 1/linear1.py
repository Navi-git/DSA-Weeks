#  Search for Target in Unsorted Array

def target_index(arr,target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

arr = [1,2,3,5,4]
target = 5
print("Index of target in array is ",target_index(arr,target))