# ==========================================
# Question 1: User Order Average Calculator
# ==========================================

def get_user_discount(user_data):
    try:
        avg_order = user_data["total_spent"]/user_data["orders"]
        print(f"Average of your order: {avg_order}")
    except KeyError:
        print("Error: Missing required user fields")
    except ZeroDivisionError:
        print("Error: User has 0 order, cannot calculate")
    except TypeError:
        print("Error: Invalid data type for calculation")

print("--- Question 1 Output ---")
get_user_discount({"name": "Nikhil", "orders": 5, "total_spent": 2500}) # Valid
get_user_discount({"name": "Nikhil", "total_spent": 2500}) # KeyError
get_user_discount({"name": "Nikhil", "orders": 0, "total_spent": 2500}) # ZeroDivisionError
get_user_discount({"name": "Nikhil", "orders": 5, "total_spent": "2500"}) # TypeError 
print()

# ==========================================
# Question 2: Safe Config File Reader
# ==========================================
def read_config(filename):
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        return {"mode": "default", "retries": 3}

print("--- Question 2 Output ---")
print(read_config("missing_config.json"))