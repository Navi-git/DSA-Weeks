# Sum of array using recursion

def sum_of_array(arr:list[int])-> int:
    if len(arr) == 0:
        return 0
    return arr[0] + sum_of_array(arr[1:])

arr = [1,2,3,4,5]
print(sum_of_array(arr))