# String reversal using recursion

def reverse_of_string(s:str)->str:
    if len(s) == 0:
        return ""
    return reverse_of_string(s[1:]) + s[0]

string = "macha"
print(reverse_of_string(string))
