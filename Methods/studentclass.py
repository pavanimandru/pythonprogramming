class student:
    passing_marks=40
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    @classmethod
    def update_passing_marks(cls,new_marks):
        cls.new_marks=new_marks

    def result(self):
        if self.marks>=student.passing_marks:
            print(self.name,"pass")
        else:
            print(self.name, "fail")
    @staticmethod
    def grade_category(marks):
        if marks>=75:
            return "A"
        elif marks>=50:
            return "B"
        else:
            return "C"

s1=student("ammu",56)
s2=student("janu",39)
student.update_passing_marks(40)
print(s1.name,"Grade",student.grade_category(s1.marks))
print(s2.name,"Grade",student.grade_category(s2.marks))