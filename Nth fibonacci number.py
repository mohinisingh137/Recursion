def fibonacci(n):
    if n == 0 or n == 1:   # Base cases
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)   # Recursive relation

n = int(input("Enter value of n: "))
print(fibonacci(n))
