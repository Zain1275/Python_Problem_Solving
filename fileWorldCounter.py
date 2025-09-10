with open("data.txt") as f :
    data = f.read().lower()


ls = data.split()


d = {}

for i in ls:
    
    temp = ls.count(i)
    # print(dit)
    
    d[i] = temp
    

print(d)

print(type(d))







