# Find the two numbers whose sum is 10 else return -1
a = [6,5,4,3,9,8]
def NumbersSumOfTarget(a: list[int]):
    for i in range(len(a)-1):
        for j in range(i+1, len(a)):
            if a[i] + a[j] == 10:
                return [a[i],a[j]]
    else:
        return -1

print(NumbersSumOfTarget(a))