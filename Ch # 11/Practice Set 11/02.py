class Animal:
    pass

class Pets(Animal):
    pass

class Dog(Pets):
    @staticmethod
    def Bark():
        print("Bow Bow...")


# Dog.Bark()

d=Dog()
d.Bark()