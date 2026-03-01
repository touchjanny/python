class BankAccount :
    #constructor
    def __init__(self,name,balance,secret):
        self.name =name
        self.__balance = balance #encapsulation #balance = luy del mean
        self.__secret =secret
    #method
    def check_balance(self,secret):
        if secret == self.__secret:
            print(f'your remaining balance is {self.__balance}')
        else:
            print("Invallid secret name")
    # def message(self,name):
    # print(f'hello{name}')
     #Withdraw
    def withdraw (self):
        amount=int(input('Input ammount to widthraw :'))
        secret= input('Input secret number :')
        if secret == self.__secret:
            remain = self.__balance - amount
            if remain <0:
                print('Invallid money')
            else:
                self.__balance = remain
                print("Withdrawal successfully. Your remain balance is", self.__balance)
        else:
            print("Invalid Secret Name")
    
# Sok=BankAccount("Sok")
dara= BankAccount("Dara", 20000,'123')
pisey = BankAccount("pisey",30000,'12')
# print("Your balace is", dara.balance)
dara.check_balance('123')
# pisey.check_balance('12)
# print(dara.message)
print('==========================')
dara.withdraw()