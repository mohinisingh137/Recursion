def find_sum(n):
    # Base case:
    if n == 1:
        return 1
    # Recursive case
    return n + find_sum(n - 1)
# Input
N = int(input())
result = find_sum(N)
print(result)
