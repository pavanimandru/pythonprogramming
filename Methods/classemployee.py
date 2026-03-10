class Employee:
    company_name="TechCorp"
    def __init__(self,name):
        self.name=name
    @classmethod
    def change_company(cls,new_name):
        cls.company_name=new_name
e1=Employee("Geetha")
e2=Employee("ammu")
Employee.change_company("Cvcorp")
print(e1.name,"works at",e1.company_name)
print(e2.name,"works at",e2.company_name)