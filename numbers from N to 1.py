def print_num(n):
    if n == 0:      # Base condition
        return      

    print(n)        

    print_num(n - 1)# Recursive call with n-1

n = int(input("Enter value of n: "))
print_num(n)
