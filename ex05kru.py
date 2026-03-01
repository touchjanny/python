class Animal:
    #constructor
    def __init__(self,name):
        self.name=name
    #method
    def eat(self):
        print("Animal is eating")
    def sleep(self):
        print("Animal is sleeping")
class Prey(Animal):
    def escape(self): #escape =រត់គេចខ្លូន
        print("Prey is running")
class Predator(Animal):
    def hunt(self):
        print("Predator is hunt") #hunt=បរបាញ់
class Eagle(Predator):
    def fly(self):
        print("Eagle is flying")
class Lion(Predator):
    def run(self):
        print("Lion is running")
class Fish(Prey,Predator):
    def swim(self):
        print("Fish is swimming")
fish =Fish(name="lyly")
fish.eat()
fish.escape()
fish.hunt()
fish.swim()