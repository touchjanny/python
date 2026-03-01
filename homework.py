class Bank:
    # constructor
    def __init__(self, name):
        self.name = name
        self.__secret = "123"
        self.__balance = 10000

    def authenticate(self, name, password):
        return name == self.name and password == self.__secret

    def display_balance(self):
        print("Your remaining balance is:", self.__balance)

    # deposit
    def deposit(self, name, password, amount):
        if self.authenticate(name, password):
            self.__balance += amount
            print("Deposit successful:", amount)
            self.display_balance()
        else:
            print("Invalid credential")

    # withdraw
    def withdraw(self, name, password, amount):
        if self.authenticate(name, password):
            if amount <= self.__balance:
                self.__balance -= amount
                print("Withdraw successful:", amount)
            else:
                print("Insufficient balance")
            self.display_balance()
        else:
            print("Invalid credential")

    # transfer
    def transfer(self, name, password, amount, to_user):
        if self.authenticate(name, password):
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"Transferred {amount} to {to_user}")
            else:
                print("Insufficient balance")
            self.display_balance()
        else:
            print("Invalid credential")

    # payment
    def payment(self, name, password, amount, service):
        if self.authenticate(name, password):
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"Payment of {amount} for {service} successful")
            else:
                print("Insufficient balance")
            self.display_balance()
        else:
            print("Invalid credential")

    # destructor
    def __del__(self):
        print("Exiting from bank...")


# -------- TEST --------
my_bank = Bank("noii")

my_bank.deposit("noii", "123", 500)
my_bank.withdraw("noii", "123", 200)
my_bank.transfer("noii", "123", 1000, "Alex")
my_bank.payment("noii", "123", 300, "Electricity Bill")
