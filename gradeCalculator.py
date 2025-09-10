class Student:
    Name = "NoName"
    Marks = []
    average= 0
    grade= None

    def __init__(self, n, m):
        self.Name = n
        self.Marks = m
    
    def average(self):
        total = 0
        for i in  self.Marks:
            total += i
        count = len(self.Marks)
        print(total)
        print(count)
        self.average = (total/count)
        return self.average
    
    def grade(self):
        if self.average >= 90:
            self.grade = "A"
            return self.grade 
        if self.average >= 8:
            self.grade = "B"
            return self.grade 
        if self.average >= 70:
            self.grade = "C"
            return self.grade 
        if self.average >= 60:
            self.grade = "D"
            return self.grade 
        if self.average < 60:
            self.grade = "F"
            return self.grade 
    
s = Student("Ali", [85, 90, 78, 92])
print(s.average())   # 86.25
print(s.grade())     # B