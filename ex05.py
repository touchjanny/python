class BankAccount:
    # constructor
    def __init__(self, name, balance, secret):
        self.name = name
        self.__balance = balance    
        self.__secret = secret      

    # method 
    def check_balance(self, secret):
        if secret == self.__secret:
            print(f"Your remaining balance is {self.__balance}")
        else:
            print("Invalid secret")

    # withdraw 
    def withdraw(self):
        amount = int(input("Input amount to withdraw: "))
        secret = input("Input secret number: ")

        if secret != self.__secret:
            print("Invalid secret")
            return

        # Check BEFORE subtracting
        if amount > self.__balance:
            print("Invalid amount - not enough money")
        elif amount <= 0:
            print("Amount must be positive")
        else:
            self.__balance -= amount
            print(f"Withdrawal successful. Your remaining balance is {self.__balance}")
dara = BankAccount("Dara", 20000, "123")
pisey = BankAccount("Pisey", 30000, "12")

print("=== Initial check ===")
dara.check_balance("123")     
dara.check_balance("999")    

print("\n=== Withdraw test for Dara ===")
dara.withdraw()              

print("\n=== Check again ===")
dara.check_balance("123")