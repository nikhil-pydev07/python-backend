def withdraw_money(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be greater than 0")
    elif amount > balance:
        raise ValueError("Insufficient balance")
    return balance - amount

balance = 500

try:
    user_input = input("Enter amount to withdraw: ")
    amount = float(user_input)
    remaining = withdraw_money(balance, amount)

except ValueError as e:
    print(f"Transaction Failed: {e}")

else:
    print(f"Success! Remaining balance: {remaining}")

finally:
    print("Transaction attempt logged")

