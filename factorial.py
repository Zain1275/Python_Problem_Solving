
# with iteration
# n = 5 
# a = 1
# for i in range(1,n+1):
#     a *= i 
#     print(a)

# print(i)

# with recursion

def factorial(n):
    if (n <=1):
        return 1
    return n * factorial(n-1)

n = 5 

print(factorial(n))

