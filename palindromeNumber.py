num = int(input("Enter number: "))
n = num
new = ""
while True:
    a = n // 10
    b = n % 10 

    print(b, end="")
    new += str(b)
    n = a 
    if a == 0:
        # i = 0
        break

print("\nLoop completed ")
print("Reversed num is: ",new)
print(int(new), num )
if num == int(new):
    print("It is palindrome number")
else:
    print("Not")


