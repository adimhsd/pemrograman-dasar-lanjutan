class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

# Membuat objek Vector
v1 = Vector(2, 3)
v2 = Vector(1, 5)

# Menambahkan dan mengurangi dua objek
v3 = v1 + v2
v4 = v1 - v2

print(v3)  # Output: Vector(3, 8)
print(v4)  # Output: Vector(1, -2)
