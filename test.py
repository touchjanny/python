class BankAccount:
    def __init__(self, name, balance, secret):
        self.name = name
        self.__balance = balance
        self.__secret = secret

    def check_balance(self):
        secret = input("Enter secret: ")
        if secret == self.__secret:
            print(f"{self.name}'s balance: {self.__balance}")
        else:
            print("Invalid secret")

    # withdraw using input
    def withdraw(self):
        secret = input("Enter secret: ")
        if secret != self.__secret:
            print("Invalid secret")
            return

        amount = int(input("Enter amount to withdraw: "))

        if amount <= 0:
            print("Amount must be positive")
        elif amount > self.__balance:
            print("Not enough balance")
        else:
            self.__balance -= amount
            print(f"Withdraw successful!")
            print(f"Remaining balance: {self.__balance}")

    # transfer using input
    def transfer(self, receiver):
        secret = input("Enter secret: ")
        if secret != self.__secret:
            print("Invalid secret")
            return

        amount = int(input(f"Enter amount to transfer to {receiver.name}: "))

        if amount <= 0:
            print("Amount must be positive")
        elif amount > self.__balance:
            print("Not enough balance")
        else:
            self.__balance -= amount
            receiver.__balance += amount
            print("Transfer successful!")
dara = BankAccount("Dara", 20000, "123")
pisey = BankAccount("Pisey", 30000, "12")

print("=== Withdraw ===")
dara.withdraw()

print("\n=== Transfer ===")
dara.transfer(pisey)

print("\n=== Check balance ===")
dara.check_balance()
pisey.check_balance()
