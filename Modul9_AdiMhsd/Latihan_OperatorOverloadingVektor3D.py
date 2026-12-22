class Vector3D:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    def __add__(self, other):
        return Vector3D(self.x + other.x, self.y + other.y, self.z + other.z)
    def __sub__(self, other):
        return Vector3D(self.x - other.x, self.y - other.y, self.z - other.z)
    def __mul__(self, scalar):
        return Vector3D(self.x * scalar, self.y * scalar, self.z * scalar)
    def __str__(self):
        return f"Vector({self.x}, {self.y}, {self.z})"

# Membuat objek Vector3D
v1 = Vector3D(1, 2, 3)
v2 = Vector3D(4, 5, 6)
# Operasi antara vektor
v3 = v1 + v2
v4 = v1 - v2
v5 = v1 * 3
print(v3)  # Output: Vector(5, 7, 9)
print(v4)  # Output: Vector(-3, -3, -3)
print(v5)  # Output: Vector(3, 6, 9)
