# Find All Occurrences of given target

def occurences_in_arr(arr, target):
    return [index for index, value in enumerate(arr) if value==target ]

print(f"Number of occurences of target in array is ",occurences_in_arr([3, 5, 2, 3, 9, 3], 3))