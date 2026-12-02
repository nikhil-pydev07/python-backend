class Car:
    def __init__(self, model, year, colour, for_sale):
        self.model = model
        self.year = year
        self.colour = colour
        self.for_sale = for_sale

    def drive(self):
        return f"You are driving {self.model}"


car1 = Car("BMW", 2025, "Black", False)
car2 = Car("Mustang", 2024, "red", True)

print(f" {car1.model} {car1.year} {car1.colour} colour, For sale = {car1.for_sale}")
print(car1.drive())
print(f" {car2.model} {car2.year} {car2.colour} colour, For sale = {car2.for_sale}")
print(car2.drive())


