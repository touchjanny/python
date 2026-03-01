class Bank:
    #constructor
    def __init__(self,name):
        self.name = name
        self.secret="999"
        self.__balance =1000
        
    def display_balance(self,name, secret):
        if name == "Janny" and secret=="999":
            print('Your remaining balance is : ',self.__balance)
        else:
            print("Invalid credential")
    #desctructor
    def __del__(self):
        print("Exiting form Bank..")
my_bank = Bank(name"Janny")
my_bank display_balancea(name='Janny',secret'999')
