# ==========================================
# Question 1: stock validation
# ==========================================

class OutofStockError(Exception): 
    pass

def place_order(stock, quantity):
    if quantity > stock:
        raise OutofStockError("Requested quantity exceeds available stock")
    return stock - quantity

for qty in(8, 2):
    try:
        remaining_stock = place_order(5, qty)
    except OutofStockError as e:
        print(f"Order Failed ({qty} items): {e}")
    else:
        print(f"Order placed ({qty} items)! Remaining stock: {remaining_stock}")

# ==========================================
# Question 2: Login Password Validator
# ==========================================

print()

class InvalidPasswordError(Exception):
    pass

def login_user(username, password):
    if len(password) < 6:
        raise InvalidPasswordError("Password must be at least 6 characters long")
    elif password != "secret123":
        raise InvalidPasswordError("Incorrect Password")
    return f"Welcome back, {username}!"

for password in ("123", "wrongpass", "secret123"):
    try:
        message = login_user("nikhil", password)
    except InvalidPasswordError as e:
        print(f"Login failed {e}")
    else:
        print(message)