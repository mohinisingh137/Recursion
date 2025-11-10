def factorial(n):
    # Base Case
    if n == 1 or n == 0:
        return 1
    # Recursive Case
    return n * factorial(n -1)

N = int(input())
result = factorial(N)
print(result)
