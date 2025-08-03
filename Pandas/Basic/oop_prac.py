class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def average(self):
        sum=0
        for mark in self.marks:
            sum += mark
        print("Average marks of", self.name, "is", sum/len(self.marks))

s1=Student("Probal", [90, 85, 88])
s1.average()
