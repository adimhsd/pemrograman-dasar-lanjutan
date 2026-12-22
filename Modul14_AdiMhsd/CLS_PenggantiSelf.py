class Person:
    species = "Homo sapiens"
    def __init__(self, name):
        self.name = name
    @classmethod
    def change_species(cls, new_species):
        cls.species = new_species
    @classmethod
    def create_anonymous(cls):
        return cls("Anonymous")

# Penggunaan
Person.change_species("Homo digitalis")
print(Person.species)  # Output: Homo digitalis
anonymous = Person.create_anonymous()
print(anonymous.name)  # Output: Anonymous
