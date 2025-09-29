# sum of n natural numbers
def sum_upto_n(n):
    if n == 1:
        return 1
    return n + sum_upto_n(n-1)

n = int(input("Enter a number:"))
print(f"Sum of {n} natural number is",sum_upto_n(n))

# Factorial of a number
def factorial(n:int)->int:
    if n==1 or n ==0 :
        return 1
    return n*factorial(n-1)
print("Factorial of given number is",factorial(n))

# Fibonacci series of a number
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)

print(f"{n}th number in Fibonacci series:",fibonacci(n))