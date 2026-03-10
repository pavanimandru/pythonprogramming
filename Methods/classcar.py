class Car:
    wheels=4
    def __init__(self,mileage):
        self.mileage=mileage
    @classmethod
    def change_wheels(self):
        Car.wheels=6
    def display_specs(self):
        print("mileage:",self.mileage)
        print("wheels:",Car.wheels)
Car1=Car(8)
Car1.change_wheels()
Car1.display_specs()