from abc import ABC
class Animal(ABC):
    def move(self):
        pass
class Human(Animal):
    def move(self):
        print("I can walk and run")
class lion(Animal):
    def move(self):
        print("I can roar")

R=Human()
R.move()
K=lion()
K.move()