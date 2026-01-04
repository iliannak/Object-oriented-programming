class Dog():
    legs = 4
    eyes = 2
    skin = "furry"
    can_fly = False
    tail = 1

    def bark(self):
        print("woof-woof")

    def play(self):
        print("the dog plays with the ball")

    def display(self):
        print(Dog.legs,Dog.eyes,Dog.skin,Dog.can_fly,Dog.tail)
german_shepherd = Dog()
labrador = Dog()
shitzu = Dog()


print(german_shepherd.skin)
print(labrador.can_fly)

shitzu.bark()
labrador.display()