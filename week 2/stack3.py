def is_balanced(expr):
    stack = []
    pair = {')': '(', ']': '[', '}': '{'}
    for char in expr:
        if char in '([{':
            stack.append(char)
        elif char in ')]}':
            if not stack or stack.pop() != pair[char]:
                return False
    return not stack

# Test
print(is_balanced("({[]})"))  