class Pet:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def speak(self):
        print(f"{self.name} says hello!")

class Dog(Pet): 
    def speak(self):
        print(f"{self.name} barks!") 

fido = Dog("Fido" , "Dog")
fido.speak() # Output: Fido barks!

class Cat(Pet): 
    def __init__(self, name, species, color):
        super().__init__(name, species)
        self.color = color
    def speak(self):
        print(f"{self.name} meows!")




