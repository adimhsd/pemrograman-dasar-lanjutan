class Person:
    count = 0
    def __init__(self, name):
        self.name = name
        Person.count += 1
    @classmethod
    def get_count(cls):
        return cls.count

# Penggunaan
person1 = Person("Adi")
person2 = Person("Debian")
print(Person.get_count())  # Output: 2
