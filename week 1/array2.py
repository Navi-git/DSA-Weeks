# Return array with all target numbers at the end of array
arr = [6,1,6,8,10,4,15,6,3,9,6]

def targetAtEnd(arr: list[int],target: int) -> list[int]:
    j=len(arr)-1
    for i in range(len(arr)):
        if i!=j:
            if arr[i]==target:
                if arr[i] != arr[j]:
                    arr[i], arr[j] = arr[j], arr[i]
                    j-=1
                else:
                    j-=1
                    arr[i], arr[j] = arr[j], arr[i]
                    j-=1
        else:
            break
    return arr

print(targetAtEnd(arr, 6))