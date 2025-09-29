# Given an array nums containing n distinct numbers in the range [0, n],
#  return the only number that is missing from the array.

def MissingNumber(arr:list[int])->int:
    for i in range(len(arr)+1):
        if i not in arr:
            return i
        
arr = [5,2,3,0,1]
print("Number missing in array using for loop method: ", MissingNumber(arr))

n = len(arr)
actual_sum = n*(n+1)/2
expected_sum = sum(arr)
print("Missing number using mehtod 2 is ",actual_sum-expected_sum)