# Check if any permutation of the string can form a palindrome.
from collections import Counter

def can_form_palindrome(s: str) -> bool:
    freq = Counter(s)
    odd_count = sum(1 for val in freq.values() if val % 2 != 0)
    return odd_count <= 1

s = "civic"
a = "hello"
print(can_form_palindrome(s))
print(can_form_palindrome(a))