def is_palindrome(s, i, j):
    if i >= j:
        return True
    if s[i] != s[j]:
        return False
    # Move inward
    return is_palindrome(s, i + 1, j - 1)

s = input().strip()
if is_palindrome(s, 0, len(s) - 1):
    print("Palindrome")
else:
    print("Not Palindrome")
