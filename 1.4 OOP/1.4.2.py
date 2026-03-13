class ClassName:
    def __init__(self, param1, param2):
        self.param1 = param1
        self.param2 = param2
    def method_name(self):
        return f"{self.param1} {self.param2}"
my_object = ClassName("Value1", "Value2")
print(my_object.method_name())


class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def get_info(self):
        return f"{self.brand} {self.model}"
my_car = Car("Toyota", "Corolla")
print(my_car.get_info())