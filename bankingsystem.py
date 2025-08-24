import os
from datetime import datetime

CUSTOMERS_FILE = "customers.txt"
TRANSACTIONS_FILE = "transactions.txt"


def create_account():
    name = input("Customer name: ")
    account = input("Account number: ")
    balance = float(input("Initial balance: "))
    with open(CUSTOMERS_FILE, "a") as f:
        f.write(f"{name},{account},{balance}\n")
    log_transaction(account, "Open Account", balance)
    print(f"Account created successfully for {name} (Account: {account})")


def deposit(account, amount):
    update_balance(account, amount)
    log_transaction(account, "Deposit", amount)
    print(f"Deposited {amount} to account {account}")


def withdraw(account, amount):
    update_balance(account, -amount)
    log_transaction(account, "Withdrawal", amount)
    print(f"Withdrew {amount} from account {account}")


def update_balance(account, amount):
    found = False
    with open(CUSTOMERS_FILE, "r") as f:
        lines = f.readlines()

    with open(CUSTOMERS_FILE, "w") as f:
        for line in lines:
            parts = line.strip().split(",")
            if parts[1] == account:
                new_balance = float(parts[2]) + amount
                if new_balance < 0:
                    print("Error: Insufficient funds.")
                    f.write(line)  # restore old line
                else:
                    line = f"{parts[0]},{parts[1]},{new_balance}\n"
                    print(f"Updated Balance: {new_balance}")
                found = True
            f.write(line)

    if not found:
        print("Error: Account not found.")


def log_transaction(account, type, amount):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(TRANSACTIONS_FILE, "a") as f:
        f.write(f"{timestamp},{account},{type},{amount}\n")


def main():
    while True:
        print("\n--- Simple Banking System ---")
        print("1. Create account\n2. Deposit\n3. Withdraw\n4. Exit")
        choice = input("Select: ")

        if choice == "1":
            create_account()
        elif choice == "2":
            account = input("Account number: ")
            amount = float(input("Amount: "))
            deposit(account, amount)
        elif choice == "3":
            account = input("Account number: ")
            amount = float(input("Amount: "))
            withdraw(account, amount)
        elif choice == "4":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()



