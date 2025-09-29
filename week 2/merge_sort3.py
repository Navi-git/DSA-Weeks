# Merge sort: Sort an Array of Objects by a Key
def merge_sort_dict(arr, key):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort_dict(arr[:mid], key)
    right = merge_sort_dict(arr[mid:], key)

    return merge_dicts(left, right, key)

def merge_dicts(left, right, key):
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i][key] <= right[j][key]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

students = [{"name": "Alice", "score": 85},
            {"name": "Bob", "score": 70},
            {"name": "Charlie", "score": 90}]

print("Sorted array: ",merge_sort_dict(students, key="score"))
