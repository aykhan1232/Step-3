class Animal:
    def __init__(self, name):
        self.name = name

    def sleep(self):
        print(f"{self.name} is sleeping")


class Dog(Animal):
    def bark(self):
        print(f"{self.name} says: Woof!")


class Cat(Animal):
    def meow(self):
        print(f"{self.name} says: Meow!")
