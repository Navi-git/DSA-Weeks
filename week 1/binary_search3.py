# Find the floor square root of a number

def floor_sqrt(x):
    if x < 2:
        return x
    
    low, high = 1, x
    result = 1
    
    while low <= high:
        mid = (low + high) // 2
        if mid * mid == x:
            return mid
        elif mid * mid < x:
            result = mid
            low = mid + 1
        else:
            high = mid - 1
    
    return result

# Test
print(f"Floor square root of 10 is {floor_sqrt(10)}")  
print(f"Floor square root of 25 is {floor_sqrt(25)}")  
print(f"Floor square root of 1 is {floor_sqrt(1)}")    
