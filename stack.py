class Stack:
    ls = []
    size= 0

    def show(self):
        for i in self.ls:
            print(i)

    def peek(self):
        if self.size == 0:
            return 0
        else:
            return self.ls[self.size-1]

    def push(self, n):
        self.ls.append(n)
        self.size = self.size +1 
    
    def pop(self):
        if self.size == 0:
            return None
        else:
            temp = self.ls[self.size-1]
            self.ls.pop(self.size-1)    
            return temp

    def Size(self):
        self.size = len(self.ls)
        return self.size
    
    def is_empty(self):
        return len(self.ls)==0
    
s = Stack()
s.push(10)
s.push(20)
print(s.pop())  # 20
