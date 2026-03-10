class course:
    total_student=0
    def __init__(self,student_name):
        self.student_name=student_name
    def enroll(self):
        course.total_student+=1
    @classmethod
    def show_total(cls):
        print("total_student:",cls.total_student)
    @staticmethod
    def is_eligible(age):
        return age>=18
s1=course("pavani")
s2=course("mounika")
s1.enroll()
s2.enroll()
course.show_total()
print("Is age 20 eligibele?",course.is_eligible(20))
print("Is age 16 eligibele?",course.is_eligible(16))