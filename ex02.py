class calc:
    #Contructor
    def __init__(self,num1,num2,ops):
        total=0
        if ops=='+':
            total=num1+num2
        elif  ops =='-':
            total =num1-num2
        elif ops =='*':
            total=num1*num2
        elif  ops=='/':
            total=num1 / num2
        else:
            print("invalid input") 
            return
        
        print("This is ",total)
        #contructor
    # def __init__(self):
    #     print("Object is destroyed")
    
calc1=calc(num1=10, num2=30, ops="+")
calc2=calc(num1=10, num2=3, ops="-")
calc3=calc(num1=10, num2=30, ops="*")
calc4=calc(num1=10, num2=2, ops="/")