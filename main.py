class Animal:
    #constructor
    def __init__(self,legs,color,name):
        self.legs=legs
        self.color=color
        self.name=name

    def eat(self):
        print('Animal is eating')
    
    def sleep(self):
        print('Animal can sleeping')

# cat =Animal()
# dog = Animal()

# print('cat has',cat.legs)
# print('my cat is ',cat.color)

# print('dog has ',dog.legs)
# print('my dog is',dog.color)

# dog.eat()
# dog.sleep()
cat=Animal(name="mew mew", legs=4,color="Black")
dog=Animal(name="kiki", legs=4, color="White")
print(cat.name,cat.legs,cat.color)
print(dog.name,dog.legs,dog.color)