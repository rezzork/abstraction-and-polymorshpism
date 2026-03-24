from abc import ABC,abstractmethod
class Animal(ABC):
    def move(self):
        pass
class human(Animal):
    def move(self):
        print("I can walk and run")
    
class dog(Animal):
    def move(self):
        print("woof woof")

class Lion(Animal):
    def move(self):
        print("rar")

r = human()
r.move()

r = dog()

r.move()

k = Lion()
k.move()

