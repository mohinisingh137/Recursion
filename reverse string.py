def reverse_str(s):
    if len(s) == 0:     # Base case
        return s
    return s[-1] + reverse_str(s[:-1])   
STR = input("Enter a string: ")
print("Reversed string:", reverse_str(STR))
