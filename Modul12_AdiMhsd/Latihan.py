class Animal:
    def move(self):
        print("Animal is moving")

class Bird(Animal):
    def fly(self):
        print("Bird is flying")

class Fish(Animal):
    def swim(self):
        print("Fish is swimming")

class Penguin(Bird, Fish):
    pass

# Buat objek penguin dan panggil metode
penguin = Penguin()
penguin.move()  # Mewarisi dari Animal
penguin.fly()   # Mewarisi dari Bird
penguin.swim()  # Mewarisi dari Fish
