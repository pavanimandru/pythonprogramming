class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def is_passed(self):
        if self.marks>40:
            return True
s1=Student("Geetha",67)
s2=Student("Jyothi",30)
if s1.is_passed():
    print(s1.name,"has passed")
else:
    print(s1.name,"has failed")
if s2.is_passed():
    print(s2.name,"has passed")
else:
    print(s2.name,"has failed")