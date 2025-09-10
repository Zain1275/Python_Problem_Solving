# it is done by iterative checking 
n = 20 
temp = True
for i in range(n+1, 1, -1):
    
    for j in range(i-1, 1, -1):
        if i % j == 0 :
            temp = False
    if temp == True:
        print(i)
    else:
        temp = True
