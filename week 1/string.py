# Write a function to replace each alphabet in the given string with
# another alphabet occurring at the n-th position from it.

def shift_characters(s: str, n: int) -> str:
    result = ""
    for char in s:
        if char.isalpha():
            offset = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - offset + n) % 26 + offset)
        else:
            result += char
    return result

s = "diamond"
n = int(input("Enter a number within 1-26 range > "))
print(shift_characters(s,n))