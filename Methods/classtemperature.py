class Temperature:
    def __init__(self,celsius):
        self.celsius=celsius
    @staticmethod
    def to_fahrenheit(celsius):
        return (celsius*9/5)+32
    def show_conversion(self):
        fahrenheit = Temperature.to_fahrenheit(self.celsius)
        print("celsius",self.celsius)
        print("fahrenheit",fahrenheit)
t1=Temperature(25)
t1.show_conversion()