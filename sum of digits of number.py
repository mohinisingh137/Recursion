def num_sum(n):
    if n == 0:            # Base case
        return 0
    return (n % 10) + num_sum(n // 10)   # Recursive step

n = int(input("Enter a number: "))
result = num_sum(n)
print("Sum of digits:", result)
