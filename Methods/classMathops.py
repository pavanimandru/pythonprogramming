class MathOps:
    @staticmethod
    def is_even(num):
        if num%2==0:
            return True
print(MathOps.is_even(17))
obj=MathOps()
print(obj.is_even(12))