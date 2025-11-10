def power(x, n):
    # Base condition
    if n == 0:
        return 1
    # Recursive step
    return x * power(x, n - 1)

x, n = map(int, input().split())
print(power(x, n))
