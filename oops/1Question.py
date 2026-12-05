class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def start_engine(self):
        print(f"The {self.brand} {self.model}'s engine has started.")
my_car = Car("Toyota", "Camry")

class ElectricCar(Car):
    def __init__(self, brand, model, battery_capacity):
        super().__init__(brand, model)
        self.battery_capacity = battery_capacity
    def start_engine(self):
        print(f"The {self.brand} {self.model}'s electric engine has started silently.")

my_electric_car = ElectricCar("Tesla", "Model S", 100)

print(my_electric_car.brand)  # Output: Tesla
print(my_electric_car.model)  # Output: Model S
print(my_electric_car.battery_capacity)  # Output: 100

my_electric_car.start_engine()  # Output: The Tesla Model S's electric engine has started silently.

my_second_car = Car("Honda", "Civic")

print(my_second_car.brand)  # Output: Honda
print(my_second_car.model)  # Output: C   ivic
my_second_car.start_engine()  # Output: The Honda Civic's engine has started.