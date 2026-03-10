class bankaccount:
    bank_name="mahindra"
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

    @classmethod
    def change_bank_name(cls,new_name):
        cls.bank_name=new_name
    def deposit(self,amount):
        self.balance=amount
    @staticmethod
    def validate_amount(amount):
        if amount>0:
            return True
b1=bankaccount("Geetha",50000)
b2=bankaccount("pavani",balance=70000)
b1.deposit(100000)
b2.deposit(30000000)
bankaccount.change_bank_name("sbi")
print("bank name",bankaccount.bank_name)
