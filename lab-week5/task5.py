class Vehicle: 
    def __init__(self, brand, model, year): 
        self.brand = brand 
        self.model = model 
        self.year = year 

    def describe(self): 
        return f"{self.brand} {self.model} {self.year}" 

class Car(Vehicle):
    def __init__(self, brand, model, year, num_doors): 
        super().__init__(brand, model, year)
        self.num_doors = num_doors 
    
    def describe(self): 
        return f"{self.num_doors}" 


class Motorcycle(Vehicle):
    def __init__(self, brand, model, year, engine_size): 
        super().__init__(brand, model, year)
        self.engine_size = engine_size

    def describe(self): 
        return f"{self.engine_size} 


class Truck(Vehicle):
    def __init__(self, brand, model, year, cargo_capacity): 
        super().__init__(brand, model, year)
        self.cargo_capacity = cargo_capacity 

    def describe(self): 
            return f"{self.cargo_capacity} 

# Create an inheritance hierarchy for a vehicle management system:
# • Base Vehicle class with common attributes (brand, model, year)
# • Subclasses: Car (with num doors), Motorcycle (with engine size), Truck (with cargo capacity)
# • Override a describe() method in each subclass to provide specific details
# • Use super() to call parent class methods where appropriate