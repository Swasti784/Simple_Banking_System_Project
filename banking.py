# Using DECORATOR for Logging
def log_action(action_name):
    def decorator(func):
        def wrapper(self, amount=None):
            # Running original function
            result = func(self, amount)

            # Logging into file
            with open("transactions.log", "a") as file:
                if amount is not None:
                    file.write(f"Name: {self.owner} |{action_name}: ${amount} | Result: {result}\n")
                else:
                    file.write(f"Name: {self.owner} |{action_name} | Result: {result}\n")

            return result
        return wrapper
    return decorator

class Account:
    def __init__(self, owner, initial_balance=0):
        self.owner = owner
        self.__balance = initial_balance  
        # Private attribute is used showing(encapsulation)

    @log_action("DEPOSIT")
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposited amount must be positive.")
        self.__balance += amount
        return f"Deposited amount: ${amount}. Current Balance = ${self.__balance}"

    @log_action("WITHDRAW")
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive.")
        if amount > self.__balance:
            raise Exception("Insufficient funds!")
        self.__balance -= amount
        return f"Withdrew amount: ${amount}. Current Balance = ${self.__balance}"

    @log_action("CHECK BALANCE")
    def check_balance(self, amount=None):
        return f"Current Balance = ${self.__balance}"

if __name__ == "__main__":
    name = input("Enter Account Holder Name: ")
    account = Account(name, 0)
    print("\n===== SIMPLE BANKING SYSTEM =====")

    while True:
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                amt = float(input("Enter amount to be deposit: $"))
                print(account.deposit(amt))
            except Exception as e:
                print("Error:", e)

        elif choice == "2":
            try:
                amt = float(input("Enter amount to withdraw: $"))
                print(account.withdraw(amt))
            except Exception as e:
                print("Error:", e)

        elif choice == "3":
            print(account.check_balance())

        elif choice == "4":
            print("Thank you for using the banking system!")
            break

        else:
            print("Invalid choice! Please try again.")
