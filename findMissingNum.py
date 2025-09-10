ls = [1,2,3,5,6]

l = len(ls)
f = True

for i in range(0,l):
    if i == 0:
        if ls[i] != 1:
            print("1 is missing!!")
            break
        continue
    else:
        if ls[i]-1 == ls[i-1]:
            pass 
        else:
            print(ls[i]-1, " is missing")
            f = False
            break

if f == True:
    print("Nothing is missing  !!")

