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

# -----------------------------------------------------------
print("="*50)
class BankAccount:
    def __init__(self, owner:str, balance: float = 0):
        self.owner = owner
        self.balance = balance

    def deposite(self, amount: float):
        if amount > 0:
            self.balance += amount
            return self.balance

    def withdraw(self, amount: float):
        if amount <= self.balance:
            self.balance -= amount
            return self.balance
        
        else:
            return "Insufficient balance"

acc = BankAccount("Nikhil", 1000)
acc2 = BankAccount("Random", 50000)
print(acc.deposite(500))
print(acc.withdraw(300))
print(acc.withdraw(2000))

print()
print(acc2.deposite(50000))

# -----------------------------------------------------------
print("="*50)

class ScraperJob:
    def __init__(self, client_name:str, rows: int):
        self.client_name = client_name
        self.rows = rows
        self.status = "Pending"

    def get_price(self):
        return (self.rows // 100) * 10

    def mark_done(self):
        self.status = "Completed"
        return f"{self.client_name}'s order of ({self.rows} rows) is {self.status}! Price: ${self.get_price()}"


order1 = ScraperJob("nikhil", 300)
order2 = ScraperJob("random", 500)
print(f"{order1.client_name}'s order is {order1.status}")
print(order1.mark_done())
print(order2.mark_done())

class PriorityJob(ScraperJob):
    def __init__(self, client_name: str, rows: int, express_fee: int = 20):
        super().__init__(client_name, rows)
        self.express_fee = express_fee 

    def get_price(self):
        return super().get_price() + self.express_fee

    def mark_done(self):
        self.status = "Completed"
        return f"{self.client_name}'s urgent order of ({self.rows} rows) is {self.status}! Price: ${self.get_price()}"

urgent_order = PriorityJob("Alex", 300)
print(urgent_order.mark_done())

# -----------------------------------------------------------
print("="*50)
class SafeWallet:
    def __init__(self, owner: str, balance: int = 0):
        self.owner = owner 
        self.__balance = balance  # Private attribute (locked from outside)

    def add_money(self, amount: int):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return f"{self.owner}'s safe balance: ${self.__balance}"

wallet = SafeWallet("Nikhil", 100)
wallet.add_money(50)
print(wallet.get_balance())

# -----------------------------------------------------------
print("="*50)
class ScraperAccount:
    def __init__(self, username: str, credits: int = 100):
        self.username = username 
        self.__credits = credits

    def run_scrape(self, rows: int):
        if rows <= self.__credits:
            self.__credits -= rows
            return f"Scraped {rows} rows! Remaining credits: {self.__credits}"
        else:
            return "Not enough credits!"

    def check_credits(self):
        return f"{self.username} has {self.__credits} credits left."

u1 = ScraperAccount("nikhil", 100)
print(u1.run_scrape(40))
print(u1.run_scrape(80))
print(u1.check_credits())